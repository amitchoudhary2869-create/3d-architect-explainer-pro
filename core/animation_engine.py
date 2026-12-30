
"""
3D ARCHITECT EXPLAINER PRO
Animation and Motion Engine

Creates structured animation specifications for
architectural and engineering documentary scenes.

Actual animation requires a connected 3D renderer.
"""

from pathlib import Path
from typing import Any
import json


class AnimationEngine:

    ANIMATION_PRESETS = {
        "construction": {
            "type": "construction_sequence",
            "easing": "smooth",
            "description": "Progressive construction of a building",
        },
        "assembly": {
            "type": "component_assembly",
            "easing": "ease_in_out",
            "description": "Structural components assemble into place",
        },
        "exploded_view": {
            "type": "exploded_view",
            "easing": "smooth",
            "description": "Components separate for technical explanation",
        },
        "vehicle_motion": {
            "type": "vehicle_motion",
            "easing": "linear",
            "description": "Physically plausible vehicle movement",
        },
        "camera_reveal": {
            "type": "cinematic_reveal",
            "easing": "ease_in_out",
            "description": "Cinematic visual reveal",
        },
        "rotation": {
            "type": "object_rotation",
            "easing": "linear",
            "description": "Controlled object rotation",
        },
    }

    def create_animation(
        self,
        subject: str,
        preset_name: str,
        duration: float = 8.0,
        start_time: float = 0.0,
        custom_instructions: str = "",
    ) -> dict[str, Any]:

        if preset_name not in self.ANIMATION_PRESETS:
            raise ValueError(
                "Unknown animation preset. Available: "
                + ", ".join(self.ANIMATION_PRESETS.keys())
            )

        if not subject.strip():
            raise ValueError("Animation subject is required.")

        if duration <= 0 or start_time < 0:
            raise ValueError("Invalid animation timing.")

        preset = self.ANIMATION_PRESETS[preset_name]

        return {
            "subject": subject,
            "preset": preset_name,
            "animation_type": preset["type"],
            "description": preset["description"],
            "start_time": start_time,
            "duration": duration,
            "end_time": start_time + duration,
            "easing": preset["easing"],
            "custom_instructions": custom_instructions,
            "quality_requirements": [
                "Smooth physically plausible motion",
                "No sudden unintended position changes",
                "Consistent object proportions",
                "Correct spatial relationships",
                "Natural acceleration and deceleration",
                "Accurate contact with surfaces",
                "No object intersections",
                "Consistent lighting and shadows",
            ],
            "generation_status": "animation_specification_ready",
        }

    def create_construction_sequence(
        self,
        building_name: str,
        stages: list[str],
        total_duration: float = 30.0,
    ) -> dict[str, Any]:

        if not building_name.strip():
            raise ValueError("Building name is required.")

        if not stages:
            raise ValueError("At least one construction stage is required.")

        if total_duration <= 0:
            raise ValueError("Total duration must be positive.")

        stage_duration = total_duration / len(stages)

        sequence = []

        for index, stage in enumerate(stages):
            start = index * stage_duration

            sequence.append({
                "stage_number": index + 1,
                "stage_name": stage,
                "start_time": round(start, 3),
                "end_time": round(start + stage_duration, 3),
                "duration": round(stage_duration, 3),
                "instruction": (
                    f"Realistically visualize the {stage} stage "
                    f"of {building_name} construction."
                ),
            })

        return {
            "subject": building_name,
            "sequence_type": "construction_timeline",
            "total_duration": total_duration,
            "total_stages": len(sequence),
            "stages": sequence,
        }

    def save_animation(
        self,
        data: dict[str, Any],
        output_path: str = "output/animation_plan.json",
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

    engine = AnimationEngine()

    construction = engine.create_construction_sequence(
        building_name="Ram Mandir",
        stages=[
            "Site preparation",
            "Foundation construction",
            "Plinth construction",
            "Structural stone assembly",
            "Shikhara construction",
            "Final architectural detailing",
        ],
        total_duration=36,
    )

    engine.save_animation(construction)

    print(json.dumps(construction, indent=4, ensure_ascii=False))
    print("\nAnimation plan generated successfully.")
