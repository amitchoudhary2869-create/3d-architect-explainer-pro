
"""
3D ARCHITECT EXPLAINER PRO
Audio and Scene Synchronization Engine

Validates scene timing and builds a synchronized
documentary timeline from narration and scene data.
"""

from pathlib import Path
from typing import Any
import json


class SynchronizationEngine:

    def synchronize(
        self,
        scenes: list[dict[str, Any]],
        audio_duration: float,
        frame_rate: int = 30,
    ) -> dict[str, Any]:

        if audio_duration <= 0:
            raise ValueError("Audio duration must be positive.")

        if frame_rate <= 0:
            raise ValueError("Frame rate must be positive.")

        if not scenes:
            raise ValueError("At least one scene is required.")

        timeline = []
        warnings = []
        previous_end = 0.0

        for index, scene in enumerate(scenes, start=1):

            start = float(scene.get("start", 0))
            end = float(scene.get("end", 0))

            if start < 0 or end <= start:
                raise ValueError(
                    f"Invalid timing in scene {index}."
                )

            if start < previous_end:
                warnings.append(
                    f"Scene {index} overlaps the previous scene."
                )

            if start > previous_end:
                warnings.append(
                    f"Timeline gap before scene {index}: "
                    f"{round(start - previous_end, 3)} seconds."
                )

            if end > audio_duration:
                warnings.append(
                    f"Scene {index} exceeds audio duration."
                )

            start_frame = round(start * frame_rate)
            end_frame = round(end * frame_rate)

            timeline.append({
                "scene_id": scene.get(
                    "scene_id",
                    f"SCENE_{index:03d}"
                ),
                "start": round(start, 3),
                "end": round(end, 3),
                "duration": round(end - start, 3),
                "start_frame": start_frame,
                "end_frame": end_frame,
                "narration": scene.get("narration", ""),
                "visual_description": scene.get(
                    "visual_description",
                    ""
                ),
                "camera_direction": scene.get(
                    "camera_direction",
                    ""
                ),
                "transition": (
                    "cut" if index == 1 else "smooth_cut"
                ),
            })

            previous_end = max(previous_end, end)

        if previous_end < audio_duration:
            warnings.append(
                "Audio continues after the final planned scene."
            )

        return {
            "audio_duration": round(audio_duration, 3),
            "frame_rate": frame_rate,
            "total_scenes": len(timeline),
            "total_frames": round(audio_duration * frame_rate),
            "timeline": timeline,
            "warnings": warnings,
            "synchronization_status": (
                "needs_review" if warnings else "timing_valid"
            ),
        }

    def save_timeline(
        self,
        data: dict[str, Any],
        output_path: str = "output/synchronized_timeline.json",
    ) -> None:

        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False,
            )


if __name__ == "__main__":

    scenes = [
        {
            "scene_id": "SCENE_001",
            "start": 0,
            "end": 8,
            "narration": "अयोध्या में भव्य राम मंदिर का निर्माण हुआ।",
            "visual_description": (
                "Photorealistic aerial view of Ram Mandir."
            ),
            "camera_direction": "Slow aerial push-in",
        },
        {
            "scene_id": "SCENE_002",
            "start": 8,
            "end": 16,
            "narration": "इसकी वास्तुकला नागर शैली पर आधारित है।",
            "visual_description": (
                "Detailed architectural view of temple shikhara."
            ),
            "camera_direction": "Slow upward camera tilt",
        },
    ]

    engine = SynchronizationEngine()

    result = engine.synchronize(
        scenes=scenes,
        audio_duration=16,
        frame_rate=30,
    )

    engine.save_timeline(result)

    print(json.dumps(result, indent=4, ensure_ascii=False))
    print("\nSynchronization timeline generated.")
