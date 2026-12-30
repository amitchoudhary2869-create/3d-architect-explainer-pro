
"""
3D ARCHITECT EXPLAINER PRO
Cinematic Camera Engine

Generates structured camera movement instructions
for architectural and engineering documentaries.

This module creates camera specifications.
Actual rendering requires a 3D engine such as Blender.
"""

from typing import Any
import json
from pathlib import Path


class CameraEngine:

    CAMERA_PRESETS = {
        "aerial_reveal": {
            "movement": "aerial_reveal",
            "description": "Slow cinematic aerial reveal",
            "start_position": [0, -30, 20],
            "end_position": [0, -10, 12],
            "lens_mm": 28,
            "duration": 8,
        },

        "push_in": {
            "movement": "push_in",
            "description": "Smooth cinematic forward movement",
            "start_position": [0, -15, 5],
            "end_position": [0, -7, 4],
            "lens_mm": 35,
            "duration": 6,
        },

        "orbit": {
            "movement": "orbit",
            "description": "Controlled camera orbit around subject",
            "start_position": [12, -12, 6],
            "end_position": [-12, -12, 6],
            "lens_mm": 35,
            "duration": 10,
        },

        "top_view": {
            "movement": "top_view",
            "description": "Vertical overhead architectural view",
            "start_position": [0, 0, 25],
            "end_position": [0, 0, 18],
            "lens_mm": 35,
            "duration": 7,
        },

        "detail_closeup": {
            "movement": "detail_closeup",
            "description": "Slow close-up of architectural details",
            "start_position": [0, -5, 3],
            "end_position": [0, -2, 3],
            "lens_mm": 70,
            "duration": 5,
        },

        "fly_through": {
            "movement": "fly_through",
            "description": "Smooth forward architectural fly-through",
            "start_position": [0, -20, 3],
            "end_position": [0, 15, 3],
            "lens_mm": 24,
            "duration": 10,
        },

        "pull_out": {
            "movement": "pull_out",
            "description": "Slow cinematic camera withdrawal",
            "start_position": [0, -5, 4],
            "end_position": [0, -25, 12],
            "lens_mm": 35,
            "duration": 7,
        },
    }

    def create_camera_setup(
        self,
        preset_name: str,
        subject: str,
        duration: float | None = None,
        aspect_ratio: str = "16:9",
    ) -> dict[str, Any]:

        if preset_name not in self.CAMERA_PRESETS:
            available = ", ".join(self.CAMERA_PRESETS.keys())
            raise ValueError(
                f"Unknown camera preset. Available: {available}"
            )

        if aspect_ratio not in {"16:9", "9:16"}:
            raise ValueError("Aspect ratio must be 16:9 or 9:16.")

        preset = self.CAMERA_PRESETS[preset_name].copy()

        shot_duration = (
            float(duration) if duration is not None
            else float(preset["duration"])
        )

        if shot_duration <= 0:
            raise ValueError("Camera duration must be positive.")

        return {
            "subject": subject,
            "preset": preset_name,
            "movement": preset["movement"],
            "description": preset["description"],
            "start_position": preset["start_position"],
            "end_position": preset["end_position"],
            "lens_mm": preset["lens_mm"],
            "duration_seconds": shot_duration,
            "aspect_ratio": aspect_ratio,
            "frame_rate": 30,
            "focus_target": subject,
            "easing": "smooth_ease_in_out",
            "motion_blur": True,
            "stabilization": "cinematic",
        }

    def save_camera_setup(
        self,
        setup: dict[str, Any],
        output_path: str = "output/camera_setup.json",
    ) -> None:

        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8") as file:
            json.dump(
                setup,
                file,
                indent=4,
                ensure_ascii=False,
            )


if __name__ == "__main__":

    engine = CameraEngine()

    setup = engine.create_camera_setup(
        preset_name="aerial_reveal",
        subject="Photorealistic Ram Mandir",
        duration=8,
        aspect_ratio="16:9",
    )

    engine.save_camera_setup(setup)

    print(json.dumps(setup, indent=4))
    print("\nCamera setup generated successfully.")
