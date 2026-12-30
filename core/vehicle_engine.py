
"""
3D ARCHITECT EXPLAINER PRO
Photorealistic Vehicle Specification Engine

Creates structured, realistic vehicle specifications
for AI visual generation and 3D production workflows.

This module does not generate or render vehicle models.
"""

from pathlib import Path
from typing import Any
import json


class VehicleEngine:

    VEHICLE_PRESETS = {
        "suv": {
            "category": "SUV",
            "body_style": "Full-size sport utility vehicle",
            "proportions": "Realistic production SUV proportions",
            "wheels": 4,
            "tyres": "Realistic rubber tyres with visible tread",
            "materials": [
                "Automotive painted metal",
                "Tempered automotive glass",
                "Realistic rubber",
                "Brushed metal",
                "Detailed plastic trim"
            ]
        },

        "sedan": {
            "category": "Sedan",
            "body_style": "Four-door passenger sedan",
            "proportions": "Realistic production sedan proportions",
            "wheels": 4,
            "tyres": "Realistic road tyres with visible tread",
            "materials": [
                "Automotive painted metal",
                "Tempered glass",
                "Rubber",
                "Chrome or metal trim"
            ]
        },

        "truck": {
            "category": "Truck",
            "body_style": "Heavy-duty commercial truck",
            "proportions": "Accurate heavy vehicle proportions",
            "wheels": 6,
            "tyres": "Heavy-duty commercial rubber tyres",
            "materials": [
                "Painted steel",
                "Industrial metal",
                "Rubber",
                "Automotive glass"
            ]
        },

        "bus": {
            "category": "Bus",
            "body_style": "Full-size passenger bus",
            "proportions": "Accurate commercial bus proportions",
            "wheels": 6,
            "tyres": "Commercial vehicle tyres",
            "materials": [
                "Painted metal",
                "Large automotive glass",
                "Rubber",
                "Interior fabric and plastic"
            ]
        }
    }

    def create_vehicle_spec(
        self,
        vehicle_name: str,
        category: str,
        purpose: str = "",
        reference_details: str = "",
    ) -> dict[str, Any]:

        if category not in self.VEHICLE_PRESETS:
            raise ValueError(
                "Category must be suv, sedan, truck or bus."
            )

        preset = self.VEHICLE_PRESETS[category]

        if not vehicle_name.strip():
            raise ValueError("Vehicle name is required.")

        return {
            "vehicle_name": vehicle_name,
            "category": preset["category"],
            "purpose": purpose,
            "body_style": preset["body_style"],
            "proportions": preset["proportions"],
            "wheel_count": preset["wheels"],
            "tyre_details": preset["tyres"],
            "materials": preset["materials"],
            "reference_details": reference_details,
            "realism_requirements": [
                "Authentic real-world vehicle design",
                "Correct wheelbase and body proportions",
                "Physically accurate chassis and suspension",
                "Realistic headlights and taillights",
                "Detailed interior and dashboard",
                "Realistic transparent glass",
                "Accurate metallic reflections",
                "Natural tyre contact with the ground",
                "Correct shadows and ambient occlusion",
                "No cartoon styling or toy-like proportions"
            ],
            "generation_status": "specification_ready"
        }

    def create_vehicle_prompt(
        self,
        specification: dict[str, Any]
    ) -> str:

        materials = ", ".join(specification["materials"])
        realism = ", ".join(
            specification["realism_requirements"]
        )

        return f"""
Create a photorealistic 3D visualization of:

VEHICLE:
{specification['vehicle_name']}

CATEGORY:
{specification['category']}

BODY STYLE:
{specification['body_style']}

PROPORTIONS:
{specification['proportions']}

WHEEL COUNT:
{specification['wheel_count']}

TYRES:
{specification['tyre_details']}

MATERIALS:
{materials}

REFERENCE DETAILS:
{specification['reference_details']}

REALISM REQUIREMENTS:
{realism}

The vehicle must look like a real manufactured vehicle,
not a cartoon, toy, illustration or futuristic fantasy design.

Use professional automotive documentary lighting,
accurate geometry, realistic reflections and detailed textures.
""".strip()

    def save_specification(
        self,
        specification: dict[str, Any],
        output_path: str = "output/vehicle_specification.json"
    ) -> None:

        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8") as file:
            json.dump(
                specification,
                file,
                indent=4,
                ensure_ascii=False
            )


if __name__ == "__main__":

    engine = VehicleEngine()

    vehicle = engine.create_vehicle_spec(
        vehicle_name="Toyota Fortuner",
        category="suv",
        purpose="Architectural documentary background vehicle",
        reference_details=(
            "Use authentic reference photographs of the exact "
            "model and generation before final production."
        )
    )

    prompt = engine.create_vehicle_prompt(vehicle)

    engine.save_specification(vehicle)

    print(prompt)
    print("\nVehicle specification generated successfully.")
