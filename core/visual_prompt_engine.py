
"""
3D ARCHITECT EXPLAINER PRO
Photorealistic Visual Prompt Engine

Creates detailed, scene-specific prompts for AI visual
generation. It prepares prompts only; image/video generation
requires an external AI provider.
"""

from pathlib import Path
from typing import Any
import json


class VisualPromptEngine:

    REALISM_RULES = [
        "Photorealistic real-world appearance",
        "Physically accurate geometry and proportions",
        "Realistic PBR materials and surface textures",
        "Natural global illumination and realistic shadows",
        "Physically plausible reflections and refractions",
        "Accurate scale and engineering details",
        "Professional architectural documentary cinematography",
        "Natural cinematic colour grading",
        "No cartoon, anime, illustration or toy-like appearance",
        "No plastic-looking surfaces or exaggerated proportions",
    ]

    VISUAL_TYPES = {
        "architectural_establishing_shot":
            "Wide architectural establishing shot",

        "architectural_detail":
            "Detailed architectural close-up",

        "aerial_view":
            "Photorealistic aerial drone view",

        "construction_sequence":
            "Realistic construction documentary scene",

        "engineering_cutaway":
            "Technically accurate engineering cutaway",

        "exploded_view":
            "Precise architectural exploded view",

        "vehicle_scene":
            "Photorealistic real-world vehicle visualization",

        "cinematic_3d_visual":
            "Cinematic photorealistic 3D documentary visualization",
    }

    def create_prompt(
        self,
        scene: dict[str, Any],
        project_style: str = "professional architectural documentary",
        aspect_ratio: str = "16:9",
    ) -> dict[str, Any]:

        if aspect_ratio not in {"16:9", "9:16"}:
            raise ValueError("Aspect ratio must be 16:9 or 9:16.")

        narration = str(scene.get("narration", "")).strip()
        visual = str(scene.get("visual_description", "")).strip()

        if not narration:
            raise ValueError("Scene narration is required.")

        if not visual:
            raise ValueError("Scene visual description is required.")

        visual_type = scene.get(
            "visual_type",
            "cinematic_3d_visual"
        )

        shot_type = self.VISUAL_TYPES.get(
            visual_type,
            self.VISUAL_TYPES["cinematic_3d_visual"]
        )

        camera = scene.get(
            "camera_direction",
            "Smooth professional cinematic camera movement"
        )

        realism_text = "; ".join(self.REALISM_RULES)

        positive_prompt = f"""
PROJECT STYLE:
{project_style}

SCENE NARRATION:
{narration}

REQUIRED VISUAL:
{visual}

SHOT TYPE:
{shot_type}

CAMERA DIRECTION:
{camera}

VISUAL QUALITY:
{realism_text}

COMPOSITION:
Create a visually clear composition that communicates the
exact subject described in the narration. Use correct real-world
scale, coherent spatial relationships and subject continuity.

ARCHITECTURAL ACCURACY:
Use plausible construction methods, structural logic,
authentic architectural details and consistent materials.
Do not invent engineering facts when a reference is supplied.

OUTPUT:
Aspect ratio: {aspect_ratio}
Professional documentary quality.
High-detail photorealistic 3D rendering.
        """.strip()

        negative_prompt = (
            "cartoon, anime, illustration, comic style, toy vehicle, "
            "low-poly, plastic material, unrealistic proportions, "
            "distorted architecture, malformed vehicles, extra wheels, "
            "incorrect perspective, floating objects, fake reflections, "
            "blurry textures, low resolution, random unrelated objects, "
            "text artifacts, watermark, logo"
        )

        return {
            "scene_id": scene.get("scene_id", "SCENE_UNKNOWN"),
            "aspect_ratio": aspect_ratio,
            "shot_type": shot_type,
            "positive_prompt": positive_prompt,
            "negative_prompt": negative_prompt,
            "realism_rules": self.REALISM_RULES,
            "generation_status": "prompt_ready",
        }

    def create_batch(
        self,
        scenes: list[dict[str, Any]],
        aspect_ratio: str = "16:9",
    ) -> dict[str, Any]:

        prompts = [
            self.create_prompt(
                scene,
                aspect_ratio=aspect_ratio
            )
            for scene in scenes
        ]

        return {
            "total_prompts": len(prompts),
            "aspect_ratio": aspect_ratio,
            "prompts": prompts,
        }

    def save_prompts(
        self,
        data: dict[str, Any],
        output_path: str = "output/visual_prompts.json",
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

    sample_scene = {
        "scene_id": "SCENE_001",
        "narration": "अयोध्या में भव्य राम मंदिर का निर्माण हुआ।",
        "visual_description": (
            "A highly detailed aerial view of Ram Mandir "
            "with realistic stone architecture."
        ),
        "visual_type": "architectural_establishing_shot",
        "camera_direction": "Slow cinematic aerial push-in",
    }

    engine = VisualPromptEngine()

    result = engine.create_prompt(
        sample_scene,
        aspect_ratio="16:9",
    )

    engine.save_prompts({
        "total_prompts": 1,
        "prompts": [result],
    })

    print(json.dumps(result, indent=4, ensure_ascii=False))
    print("\nPhotorealistic visual prompt generated.")
