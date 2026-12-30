
"""
3D ARCHITECT EXPLAINER PRO
Voice Intelligence Engine

Analyzes narration audio and produces timing metadata
for documentary scene planning.

Note:
This module detects audio activity and pauses.
It does not perform speech-to-text or exact word alignment.
"""

from pathlib import Path
import json
from typing import Any

import librosa
import numpy as np


class VoiceAnalyzer:
    def __init__(
        self,
        silence_threshold_db: float = 35.0,
        min_silence_duration: float = 0.35,
    ):
        self.silence_threshold_db = silence_threshold_db
        self.min_silence_duration = min_silence_duration

    def analyze(self, audio_path: str) -> dict[str, Any]:
        """Analyze narration audio and return timing information."""

        path = Path(audio_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Audio file not found: {audio_path}"
            )

        audio, sample_rate = librosa.load(
            str(path),
            sr=None,
            mono=True
        )

        if len(audio) == 0:
            raise ValueError("The audio file is empty.")

        duration = float(len(audio) / sample_rate)

        intervals = librosa.effects.split(
            audio,
            top_db=self.silence_threshold_db,
            frame_length=2048,
            hop_length=512,
        )

        speech_regions = []
        for start_sample, end_sample in intervals:
            start = float(start_sample / sample_rate)
            end = float(end_sample / sample_rate)

            if end - start >= 0.05:
                speech_regions.append({
                    "start": round(start, 3),
                    "end": round(end, 3),
                    "duration": round(end - start, 3),
                })

        pauses = []
        previous_end = 0.0

        for region in speech_regions:
            gap = region["start"] - previous_end

            if gap >= self.min_silence_duration:
                pauses.append({
                    "start": round(previous_end, 3),
                    "end": round(region["start"], 3),
                    "duration": round(gap, 3),
                })

            previous_end = region["end"]

        if duration - previous_end >= self.min_silence_duration:
            pauses.append({
                "start": round(previous_end, 3),
                "end": round(duration, 3),
                "duration": round(duration - previous_end, 3),
            })

        rms = librosa.feature.rms(y=audio)[0]

        return {
            "audio_file": path.name,
            "duration_seconds": round(duration, 3),
            "sample_rate": sample_rate,
            "total_speech_regions": len(speech_regions),
            "total_pauses": len(pauses),
            "speech_regions": speech_regions,
            "pauses": pauses,
            "average_rms": round(float(np.mean(rms)), 6),
            "peak_rms": round(float(np.max(rms)), 6),
            "analysis_status": "completed",
        }

    def save_report(
        self,
        analysis: dict[str, Any],
        output_path: str
    ) -> None:
        """Save analysis data as a JSON report."""

        destination = Path(output_path)
        destination.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with destination.open("w", encoding="utf-8") as file:
            json.dump(
                analysis,
                file,
                indent=4,
                ensure_ascii=False
            )


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Analyze documentary voice-over audio."
    )

    parser.add_argument(
        "audio",
        help="Path to narration audio file"
    )

    parser.add_argument(
        "--output",
        default="output/voice_analysis.json",
        help="Path for the JSON analysis report"
    )

    args = parser.parse_args()

    analyzer = VoiceAnalyzer()
    result = analyzer.analyze(args.audio)
    analyzer.save_report(result, args.output)

    print(json.dumps(result, indent=4))
    print(f"\nReport saved to: {args.output}")
