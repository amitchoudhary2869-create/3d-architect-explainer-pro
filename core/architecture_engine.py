
"""
3D ARCHITECT EXPLAINER PRO
Architectural Accuracy Engine

Creates structured architectural specifications and
visualization prompts for documentary production.

Engineering accuracy must be verified against reliable
drawings, dimensions and technical references.
"""

from pathlib import Path
from typing import Any
import json


class ArchitectureEngine:

    BUILDING_TYPES = {
        "temple": [
            "foundation",
            "plinth",
            "mandapa",
            "sanctum",
            "shikhara",
            "ornamental_elements",
        ],
        "residential": [
            "foundation",
            "plinth",
            "columns",
            "beams",
            "walls",
            "floors",
            "roof",
            "doors_and_windows",
        ],
        "commercial": [
            "foundation",
            "structural_frame",
            "columns",
            "beams",
            "floor_slabs",
            "facade",
            "roof",
        ],
        "bridge": [
            "foundation",
            "abutments",
            "piers",
            "girders",
            "deck",
            "bearings",
        ],
    }

    VIEW_TYPES = {
        "exterior": "Complete exterior architectural view",
        "interior": "Detailed interior architectural view",
        "cross_section": "Accurate architectural cross-section",
        "exploded_view": "Separated structural components",
        "foundation": "Foundation and soil layer visualization",
        "top_view": "Architectural overhead plan view",
        "construction": "Step-by-step construction visualization",
    }

    def create_architecture_spec(
        self,
        building_name: str,
        building_type: str,
        architectural_style: str,
        reference_details: str = "",
        verified_dimensions: dict[str, Any] | None = None,
    ) -> dict[str, Any]:

        if building_type not in self.BUILDING_TYPES:
            raise ValueError(
                "Unsupported building type. Choose: "
                + ", ".join(self.BUILDING_TYPES.keys())
            )

        if not building_name.strip():
            raise ValueError("Building name is required.")

        if not architectural_style.strip():
            raise ValueError("Architectural style is required.")

        return {
            "building_name": building_name,
            "building_type": building_type,
            "architectural_style": architectural_style,
            "structural_components": self.BUILDING_TYPES[
                building_type
            ],
            "reference_details": reference_details,
            "verified_dimensions": verified_dimensions or {},
            "accuracy_rules": [
                "Preserve authentic architectural proportions",
                "Use technically plausible structural systems",
                "Maintain correct component relationships",
                "Use realistic stone, concrete, steel or timber",
                "Respect gravity and structural load paths",
                "Avoid unsupported construction claims",
                "Use verified dimensions when available",
                "Do not invent hidden structural details",
            ],
            "verification_status": (
                "reference_required"
                if not verified_dimensions
                else "dimensions_provided_require_verification"
            ),
        }

    def create_architecture_prompt(
        self,
        specification: dict[str, Any],
        view_type: str = "exterior",
        aspect_ratio: str = "16:9",
    ) -> dict[str, Any]:

        if view_type not in self.VIEW_TYPES:
            raise ValueError(
                f"Unsupported view type: {view_type}"
            )

        if aspect_ratio not in {"16:9", "9:16"}:
            raise ValueError("Aspect ratio must be 16:9 or 9:16.")

        components = ", ".join(
            specification["structural_components"]
        )

        rules = "; ".join(
            specification["accuracy_rules"]
        )

        prompt = f"""
BUILDING:
{specification['building_name']}

BUILDING TYPE:
{specification['building_type']}

ARCHITECTURAL STYLE:
{specification['architectural_style']}

REQUESTED VIEW:
{self.VIEW_TYPES[view_type]}

STRUCTURAL COMPONENTS:
{components}

REFERENCE DETAILS:
{specification['reference_details']}

VERIFIED DIMENSIONS:
{json.dumps(specification['verified_dimensions'])}

ACCURACY REQUIREMENTS:
{rules}

VISUAL QUALITY:
Photorealistic architectural 3D documentary visualization.
Authentic materials, accurate geometry, realistic lighting,
physically plausible shadows and professional cinematography.

Do not fabricate dimensions or claim unverified engineering
details as factual.

OUTPUT ASPECT RATIO:
{aspect_ratio}
        """.strip()

        return {
            "building_name": specification["building_name"],
            "view_type": view_type,
            "aspect_ratio": aspect_ratio,
            "prompt": prompt,
            "verification_status": specification[
                "verification_status"
            ],
        }

    def save_data(
        self,
        data: dict[str, Any],
        output_path: str = "output/architecture_specification.json",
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

    engine = ArchitectureEngine()

    specification = engine.create_architecture_spec(
        building_name="Ram Mandir Ayodhya",
        building_type="temple",
        architectural_style="Nagara architectural style",
        reference_details=(
            "Use verified architectural drawings and "
            "reliable construction documentation."
        ),
    )

    result = engine.create_architecture_prompt(
        specification,
        view_type="cross_section",
        aspect_ratio="16:9",
    )

    engine.save_data(specification)

    print(json.dumps(result, indent=4, ensure_ascii=False))
    print("\nArchitectural specification generated.")
