
"""
3D ARCHITECT EXPLAINER PRO
Lighting and Material Engine

Creates physically based lighting and material specifications
for photorealistic architectural documentary scenes.

Actual rendering requires a 3D renderer such as Blender.
"""

from pathlib import Path
from typing import Any
import json


class LightingMaterialEngine:

    LIGHTING_PRESETS = {
        "daylight": {
            "type": "Natural daylight",
            "intensity": "Physically plausible daylight exposure",
            "temperature_kelvin": 5600,
            "shadows": "Soft natural directional shadows",
        },
        "sunset": {
            "type": "Golden hour sunlight",
            "intensity": "Warm cinematic sunlight",
            "temperature_kelvin": 3500,
            "shadows": "Long warm directional shadows",
        },
        "night": {
            "type": "Night architectural lighting",
            "intensity": "Controlled practical and environmental lights",
            "temperature_kelvin": 4200,
            "shadows": "Realistic low-light shadows",
        },
        "studio": {
            "type": "Professional studio lighting",
            "intensity": "Balanced key, fill and rim lighting",
            "temperature_kelvin": 5500,
            "shadows": "Controlled soft studio shadows",
        },
        "overcast": {
            "type": "Overcast natural lighting",
            "intensity": "Soft diffused environmental light",
            "temperature_kelvin": 6500,
            "shadows": "Low-contrast diffuse shadows",
        },
    }

    MATERIAL_PRESETS = {
        "sandstone": {
            "base": "Natural sandstone",
            "surface": "Fine-grained stone texture",
            "roughness": 0.78,
            "metallic": 0.0,
        },
        "marble": {
            "base": "Natural marble",
            "surface": "Subtle mineral veins and polished areas",
            "roughness": 0.25,
            "metallic": 0.0,
        },
        "concrete": {
            "base": "Architectural concrete",
            "surface": "Realistic pores and subtle imperfections",
            "roughness": 0.85,
            "metallic": 0.0,
        },
        "steel": {
            "base": "Structural steel",
            "surface": "Brushed industrial metal",
            "roughness": 0.35,
            "metallic": 1.0,
        },
        "glass": {
            "base": "Architectural glass",
            "surface": "Physically plausible transparent glass",
            "roughness": 0.05,
            "metallic": 0.0,
        },
        "wood": {
            "base": "Natural wood",
            "surface": "Visible realistic grain and fine imperfections",
            "roughness": 0.55,
            "metallic": 0.0,
        },
    }

    def create_lighting_setup(
        self,
        preset_name: str,
        environment: str = "Architectural documentary scene",
    ) -> dict[str, Any]:

        if preset_name not in self.LIGHTING_PRESETS:
            raise ValueError(
                f"Unknown lighting preset: {preset_name}"
            )

        preset = self.LIGHTING_PRESETS[preset_name].copy()

        return {
            "environment": environment,
            "preset": preset_name,
            "lighting": preset,
            "rendering_requirements": [
                "Physically based global illumination",
                "Realistic ambient occlusion",
                "Natural light falloff",
                "Accurate contact shadows",
                "Physically plausible reflections",
                "Balanced exposure without clipped highlights",
                "Natural colour reproduction",
            ],
        }

    def create_material(
        self,
        material_name: str,
        custom_details: str = "",
    ) -> dict[str, Any]:

        if material_name not in self.MATERIAL_PRESETS:
            raise ValueError(
                "Unsupported material. Available: "
                + ", ".join(self.MATERIAL_PRESETS.keys())
            )

        material = self.MATERIAL_PRESETS[material_name].copy()

        return {
            "material_name": material_name,
            **material,
            "custom_details": custom_details,
            "shader_type": "Principled BSDF",
            "texture_requirements": [
                "Base colour map",
                "Roughness map",
                "Normal or bump map",
                "Physically consistent surface detail",
            ],
            "quality": "Photorealistic PBR",
        }

    def save_data(
        self,
        data: dict[str, Any],
        output_path: str,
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

    engine = LightingMaterialEngine()

    lighting = engine.create_lighting_setup(
        "daylight",
        "Ram Mandir exterior documentary scene",
    )

    stone = engine.create_material(
        "sandstone",
        "Detailed natural stone with realistic surface variation",
    )

    result = {
        "lighting": lighting,
        "material": stone,
    }

    engine.save_data(
        result,
        "output/lighting_material_setup.json",
    )

    print(json.dumps(result, indent=4, ensure_ascii=False))
    print("\nLighting and material setup generated.")
