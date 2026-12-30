
from pathlib import Path
from typing import Any
import json

from core.scene_intelligence import SceneIntelligence
from core.visual_prompt_engine import VisualPromptEngine
from core.camera_engine import CameraEngine
from core.quality_control import QualityControl


class ProjectPipeline:
    """
    Connects the core documentary planning engines.

    This pipeline generates production specifications.
    It does not render actual 3D videos.
    """

    def __init__(self):
        self.intelligence = SceneIntelligence()
        self.visual_engine = VisualPromptEngine()
        self.camera_engine = CameraEngine()
        self.quality_control = QualityControl()

    def load_project(self, project_path: str) -> dict:
        path = Path(project_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Project not found: {project_path}"
            )

        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def process_scene(self, scene: dict) -> dict:
        narration = scene.get("narration", "")
        visual_description = scene.get(
            "visual_description", ""
        )

        intelligence = self.intelligence.analyze(
            narration
        )

        visual_prompt = self.visual_engine.generate(
            scene
        )

        camera_plan = self.camera_engine.generate(
            scene
        )

        return {
            "scene_id": scene.get("scene_id"),
            "narration": narration,
            "timing": {
                "start": scene.get("start_time"),
                "end": scene.get("end_time")
            },
            "intelligence": intelligence,
            "visual_description": visual_description,
            "visual_prompt": visual_prompt,
            "camera_plan": camera_plan
        }

    def run(self, project_path: str) -> dict:
        project = self.load_project(project_path)

        processed_scenes = []

        for scene in project.get("scenes", []):
            processed_scenes.append(
                self.process_scene(scene)
            )

        report = {
            "project_name": project.get("project_name"),
            "video_settings": project.get("video", {}),
            "total_scenes": len(processed_scenes),
            "scenes": processed_scenes
        }

        return report

    def save_report(
        self,
        report: dict,
        output_path: str
    ) -> None:
        path = Path(output_path)
        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with path.open("w", encoding="utf-8") as file:
            json.dump(
                report,
                file,
                indent=2,
                ensure_ascii=False
            )
