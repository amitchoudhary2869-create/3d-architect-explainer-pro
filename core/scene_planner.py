
"""
3D ARCHITECT EXPLAINER PRO
Scene Planner Engine

Creates structured documentary scenes from narration
segments and voice analysis timing data.
"""

from typing import Any
from pathlib import Path
import json


class ScenePlanner:
    def __init__(self, default_aspect_ratio: str = "16:9"):
        if default_aspect_ratio not in {"16:9", "9:16"}:
            raise ValueError("Aspect ratio must be 16:9 or 9:16.")

        self.default_aspect_ratio = default_aspect_ratio

    def plan_scenes(
        self,
        segments: list[dict[str, Any]],
        project_title: str = "Untitled Documentary",
        aspect_ratio: str | None = None,
    ) -> dict[str, Any]:
        """
        Create a scene plan from manually prepared narration segments.

        Each segment should contain:
        - narration: spoken content
        - start: start time in seconds
        - end: end time in seconds
        - visual_description: optional visual direction
        """

        ratio = aspect_ratio or self.default_aspect_ratio

        if ratio not in {"16:9", "9:16"}:
            raise ValueError("Aspect ratio must be 16:9 or 9:16.")

        scenes = []

        for index, segment in enumerate(segments, start=1):
            narration = str(segment.get("narration", "")).strip()

            if not narration:
                raise ValueError(
                    f"Segment {index} has no narration text."
                )

            start = float(segment.get("start", 0))
            end = float(segment.get("end", 0))

            if start < 0 or end <= start:
                raise ValueError(
                    f"Invalid timing in segment {index}."
                )

            scenes.append({
                "scene_id": f"SCENE_{index:03d}",
                "start": round(start, 3),
                "end": round(end, 3),
                "duration": round(end - start, 3),
                "narration": narration,
                "visual_description": segment.get(
                    "visual_description",
                    "Create a photorealistic 3D documentary visual "
                    "that accurately represents the narration."
                ),
                "visual_type": segment.get(
                    "visual_type",
                    "cinematic_3d_visual"
                ),
                "camera_direction": segment.get(
                    "camera_direction",
                    "Slow cinematic camera movement"
                ),
                "technical_notes": segment.get(
                    "technical_notes",
                    []
                ),
            })

        return {
            "project_title": project_title,
            "aspect_ratio": ratio,
            "total_scenes": len(scenes),
            "total_duration": (
                round(max(scene["end"] for scene in scenes), 3)
                if scenes else 0
            ),
            "scenes": scenes,
        }

    def save_plan(
        self,
        plan: dict[str, Any],
        output_path: str = "output/scene_plan.json"
    ) -> None:
        destination = Path(output_path)
        destination.parent.mkdir(parents=True, exist_ok=True)

        with destination.open("w", encoding="utf-8") as file:
            json.dump(
                plan,
                file,
                indent=4,
                ensure_ascii=False
            )


if __name__ == "__main__":
    sample_segments = [
        {
            "start": 0,
            "end": 8,
            "narration": "अयोध्या में एक भव्य राम मंदिर का निर्माण हुआ।",
            "visual_description": (
                "Photorealistic aerial establishing shot of "
                "the Ram Mandir in Ayodhya."
            ),
            "visual_type": "architectural_establishing_shot",
            "camera_direction": "Slow aerial push-in"
        },
        {
            "start": 8,
            "end": 16,
            "narration": "इस मंदिर की वास्तुकला पारंपरिक नागर शैली पर आधारित है।",
            "visual_description": (
                "Detailed 3D architectural view showing the "
                "temple shikhara and traditional design."
            ),
            "visual_type": "architectural_detail",
            "camera_direction": "Slow upward camera tilt"
        }
    ]

    planner = ScenePlanner()
    scene_plan = planner.plan_scenes(
        sample_segments,
        project_title="Ram Mandir Documentary",
        aspect_ratio="16:9"
    )

    planner.save_plan(scene_plan)

    print(json.dumps(scene_plan, indent=4, ensure_ascii=False))
    print("\nScene plan generated successfully.")
