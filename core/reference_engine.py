
"""
3D ARCHITECT EXPLAINER PRO
Reference and Research Engine

Organizes research sources, reference images and
verified technical information for documentary scenes.

This module does not independently verify external sources.
"""

from pathlib import Path
from typing import Any
from urllib.parse import urlparse
import json


class ReferenceEngine:

    def __init__(self):
        self.references: list[dict[str, Any]] = []

    def add_reference(
        self,
        title: str,
        source_url: str,
        reference_type: str,
        description: str = "",
        verified: bool = False,
    ) -> dict[str, Any]:

        if not title.strip():
            raise ValueError("Reference title is required.")

        parsed = urlparse(source_url)

        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise ValueError("A valid HTTP or HTTPS source URL is required.")

        if reference_type not in {
            "image",
            "drawing",
            "document",
            "video",
            "technical_report",
            "official_source",
        }:
            raise ValueError("Unsupported reference type.")

        reference = {
            "reference_id": f"REF_{len(self.references) + 1:03d}",
            "title": title,
            "source_url": source_url,
            "reference_type": reference_type,
            "description": description,
            "verified": bool(verified),
            "verification_note": (
                "Verified by project researcher."
                if verified
                else "Verification required."
            ),
        }

        self.references.append(reference)
        return reference

    def add_technical_fact(
        self,
        fact: str,
        source_reference_ids: list[str],
        unit: str = "",
        verification_status: str = "unverified",
    ) -> dict[str, Any]:

        if not fact.strip():
            raise ValueError("Technical fact cannot be empty.")

        if verification_status not in {
            "verified",
            "unverified",
            "conflicting",
        }:
            raise ValueError("Invalid verification status.")

        known_ids = {
            item["reference_id"]
            for item in self.references
        }

        missing_ids = [
            ref_id for ref_id in source_reference_ids
            if ref_id not in known_ids
        ]

        if missing_ids:
            raise ValueError(
                f"Unknown reference IDs: {missing_ids}"
            )

        return {
            "fact": fact,
            "unit": unit,
            "source_reference_ids": source_reference_ids,
            "verification_status": verification_status,
            "must_be_reviewed": verification_status != "verified",
        }

    def map_scene_references(
        self,
        scene_id: str,
        reference_ids: list[str],
    ) -> dict[str, Any]:

        known_ids = {
            item["reference_id"]
            for item in self.references
        }

        missing = [
            ref_id for ref_id in reference_ids
            if ref_id not in known_ids
        ]

        if missing:
            raise ValueError(
                f"Unknown reference IDs: {missing}"
            )

        return {
            "scene_id": scene_id,
            "reference_ids": reference_ids,
            "reference_count": len(reference_ids),
        }

    def export_research(
        self,
        technical_facts: list[dict[str, Any]] | None = None,
        scene_mappings: list[dict[str, Any]] | None = None,
        output_path: str = "output/research_database.json",
    ) -> None:

        data = {
            "total_references": len(self.references),
            "references": self.references,
            "technical_facts": technical_facts or [],
            "scene_mappings": scene_mappings or [],
        }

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

    engine = ReferenceEngine()

    reference = engine.add_reference(
        title="Official architectural documentation",
        source_url="https://example.com/architecture",
        reference_type="official_source",
        description="Replace with an actual authoritative source.",
        verified=False,
    )

    fact = engine.add_technical_fact(
        fact="Example architectural dimension",
        source_reference_ids=[
            reference["reference_id"]
        ],
        unit="metres",
        verification_status="unverified",
    )

    mapping = engine.map_scene_references(
        scene_id="SCENE_001",
        reference_ids=[
            reference["reference_id"]
        ],
    )

    engine.export_research(
        technical_facts=[fact],
        scene_mappings=[mapping],
    )

    print("Research database generated successfully.")
