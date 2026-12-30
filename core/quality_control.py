
"""
3D ARCHITECT EXPLAINER PRO
Quality Control and Validation Engine

Validates documentary production data before rendering.
"""

from pathlib import Path
from typing import Any
import json


class QualityControl:

    def validate_project(
        self,
        scenes: list[dict[str, Any]],
        aspect_ratio: str = "16:9",
        frame_rate: int = 30,
    ) -> dict[str, Any]:

        errors = []
        warnings = []
        passed = []

        if aspect_ratio not in {"16:9", "9:16"}:
            errors.append("Unsupported aspect ratio.")
        else:
            passed.append("Aspect ratio is valid.")

        if frame_rate <= 0:
            errors.append("Frame rate must be positive.")
        else:
            passed.append("Frame rate is valid.")

        if not scenes:
            errors.append("Project contains no scenes.")

        previous_end = 0.0

        for index, scene in enumerate(scenes, start=1):

            scene_id = scene.get(
                "scene_id",
                f"SCENE_{index:03d}"
            )

            narration = str(
                scene.get("narration", "")
            ).strip()

            visual = str(
                scene.get("visual_description", "")
            ).strip()

            if not narration:
                errors.append(
                    f"{scene_id}: narration is missing."
                )

            if not visual:
                errors.append(
                    f"{scene_id}: visual description is missing."
                )

            if not scene.get("camera_direction"):
                warnings.append(
                    f"{scene_id}: camera direction is missing."
                )

            if "start" not in scene or "end" not in scene:
                errors.append(
                    f"{scene_id}: timing information is missing."
                )
                continue

            try:
                start = float(scene["start"])
                end = float(scene["end"])
            except (TypeError, ValueError):
                errors.append(
                    f"{scene_id}: timing must be numeric."
                )
                continue

            if start < 0 or end <= start:
                errors.append(
                    f"{scene_id}: invalid scene timing."
                )
                continue

            if start < previous_end:
                warnings.append(
                    f"{scene_id}: overlaps previous scene."
                )

            previous_end = max(previous_end, end)

        if not errors:
            passed.append("Scene structure validation passed.")

        if not warnings:
            passed.append("No timeline or camera warnings.")

        status = (
            "failed" if errors
            else "passed_with_warnings" if warnings
            else "passed"
        )

        return {
            "project_status": status,
            "total_scenes": len(scenes),
            "aspect_ratio": aspect_ratio,
            "frame_rate": frame_rate,
            "passed_checks": passed,
            "warnings": warnings,
            "errors": errors,
            "render_ready": len(errors) == 0,
        }

    def save_report(
        self,
        report: dict[str, Any],
        output_path: str = "output/quality_report.json",
    ) -> None:

        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8") as file:
            json.dump(
                report,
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
            "narration": "मंदिर की वास्तुकला अत्यंत विशेष है।",
            "visual_description": (
                "Detailed architectural visualization."
            ),
            "camera_direction": "Slow architectural orbit",
        },
    ]

    qc = QualityControl()

    report = qc.validate_project(
        scenes,
        aspect_ratio="16:9",
        frame_rate=30,
    )

    qc.save_report(report)

    print(json.dumps(report, indent=4, ensure_ascii=False))
    print("\nQuality control completed.")
