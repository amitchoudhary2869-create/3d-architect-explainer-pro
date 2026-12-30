
import json
from pathlib import Path

from core.scene_intelligence import SceneIntelligence
from core.visual_prompt_engine import VisualPromptEngine
from core.camera_engine import CameraEngine
from core.quality_control import QualityControl


class ProjectPipeline:

    def __init__(self):
        self.intelligence = SceneIntelligence()
        self.visual_engine = VisualPromptEngine()
        self.camera_engine = CameraEngine()
        self.quality_control = QualityControl()

    def load_project(self, project_path):
        path = Path(project_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Project not found: {project_path}"
            )

        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def process_scene(self, scene, aspect_ratio):

        narration = scene["narration"]
        visual_description = scene["visual_description"]

        start = float(scene["start_time"])
        end = float(scene["end_time"])
        duration = end - start

        intelligence = self.intelligence.analyze_narration(
            narration
        )

        visual_prompt = self.visual_engine.create_prompt(
            scene,
            aspect_ratio=aspect_ratio
        )

        camera_data = scene.get("camera", {})

        movement = camera_data.get(
            "movement", "push_in"
        )

        preset_map = {
            "slow_push_in": "push_in",
            "slow_orbit": "orbit",
            "aerial_reveal": "aerial_reveal",
            "top_view": "top_view",
            "detail_closeup": "detail_closeup",
            "fly_through": "fly_through",
            "pull_out": "pull_out"
        }

        preset = preset_map.get(movement, movement)

        if preset not in self.camera_engine.CAMERA_PRESETS:
            preset = "push_in"

        camera_plan = self.camera_engine.create_camera_setup(
            preset_name=preset,
            subject=visual_description,
            duration=duration,
            aspect_ratio=aspect_ratio
        )

        return {
            "scene_id": scene["scene_id"],
            "narration": narration,
            "timing": {
                "start": start,
                "end": end,
                "duration": duration
            },
            "intelligence": intelligence,
            "visual_description": visual_description,
            "visual_prompt": visual_prompt,
            "camera_plan": camera_plan
        }

    def run(self, project_path):

        project = self.load_project(project_path)

        video = project["video"]
        aspect_ratio = video["aspect_ratio"]

        scenes = project["scenes"]

        qc_scenes = []

        for scene in scenes:
            qc_scenes.append({
                "scene_id": scene["scene_id"],
                "start": scene["start_time"],
                "end": scene["end_time"],
                "narration": scene["narration"],
                "visual_description": scene["visual_description"],
                "camera_direction": scene.get(
                    "camera", {}
                ).get("movement", "")
            })

        qc_report = self.quality_control.validate_project(
            scenes=qc_scenes,
            aspect_ratio=aspect_ratio,
            frame_rate=video["fps"]
        )

        if not qc_report["render_ready"]:
            raise ValueError(
                "Project failed quality control: "
                + json.dumps(
                    qc_report["errors"],
                    ensure_ascii=False
                )
            )

        processed_scenes = []

        for scene in scenes:
            processed_scenes.append(
                self.process_scene(scene, aspect_ratio)
            )

        return {
            "project_name": project["project_name"],
            "video_settings": video,
            "total_scenes": len(processed_scenes),
            "quality_control": qc_report,
            "scenes": processed_scenes,
            "production_status": "planning_completed",
            "render_status": "not_rendered"
        }

    def save_report(self, report, output_path):

        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8") as file:
            json.dump(
                report,
                file,
                indent=2,
                ensure_ascii=False
            )
