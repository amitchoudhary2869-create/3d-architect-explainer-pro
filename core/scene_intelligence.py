
"""
3D ARCHITECT EXPLAINER PRO
AI Scene Intelligence Engine

Classifies narration into visual categories and creates
scene-specific visual direction.

This is a rule-based baseline. Advanced semantic understanding
will later use an integrated language model.
"""

from pathlib import Path
from typing import Any
import json
import re


class SceneIntelligence:

    VISUAL_RULES = {
        "foundation": {
            "keywords": [
                "नींव", "foundation", "soil", "मिट्टी",
                "जमीन", "भूमि"
            ],
            "visual_type": "foundation",
            "camera": "Underground cutaway with slow camera descent",
            "description": "Show realistic soil and foundation layers."
        },

        "construction": {
            "keywords": [
                "निर्माण", "बनाया", "बनाने", "तैयार",
                "construction", "assembly", "निर्मित"
            ],
            "visual_type": "construction_sequence",
            "camera": "Cinematic construction progress reveal",
            "description": "Show a realistic construction process."
        },

        "architecture": {
            "keywords": [
                "वास्तुकला", "शैली", "डिजाइन",
                "architecture", "architectural", "नागर"
            ],
            "visual_type": "architectural_detail",
            "camera": "Slow architectural detail orbit",
            "description": "Show accurate architectural details."
        },

        "vehicle": {
            "keywords": [
                "गाड़ी", "वाहन", "ट्रक", "कार",
                "vehicle", "truck", "car", "bus"
            ],
            "visual_type": "vehicle_scene",
            "camera": "Smooth automotive tracking shot",
            "description": "Show a photorealistic real-world vehicle."
        },

        "interior": {
            "keywords": [
                "अंदर", "कक्ष", "कमरा", "interior",
                "hall", "room", "sanctum"
            ],
            "visual_type": "interior",
            "camera": "Smooth interior walkthrough",
            "description": "Show a realistic interior view."
        },

        "aerial": {
            "keywords": [
                "ऊपर से", "हवाई", "आसमान",
                "aerial", "drone", "overhead"
            ],
            "visual_type": "aerial_view",
            "camera": "Slow aerial drone movement",
            "description": "Show a detailed aerial view."
        },
    }

    def analyze_narration(
        self,
        narration: str,
    ) -> dict[str, Any]:

        if not narration or not narration.strip():
            raise ValueError("Narration cannot be empty.")

        normalized = narration.lower()
        matched_categories = []

        for category, rule in self.VISUAL_RULES.items():

            matches = [
                keyword
                for keyword in rule["keywords"]
                if keyword.lower() in normalized
            ]

            if matches:
                matched_categories.append({
                    "category": category,
                    "matched_keywords": matches,
                    "visual_type": rule["visual_type"],
                    "camera_direction": rule["camera"],
                    "visual_description": rule["description"],
                })

        if matched_categories:
            selected = matched_categories[0]
            confidence = "rule_match"
        else:
            selected = {
                "category": "general",
                "matched_keywords": [],
                "visual_type": "cinematic_3d_visual",
                "camera_direction": "Slow cinematic push-in",
                "visual_description": (
                    "Create a relevant photorealistic visual "
                    "based on the complete narration context."
                ),
            }
            confidence = "fallback"

        return {
            "narration": narration,
            "selected_visual": selected,
            "alternative_matches": matched_categories[1:],
            "classification_method": "keyword_based",
            "confidence": confidence,
            "requires_semantic_review": True,
        }

    def analyze_scenes(
        self,
        scenes: list[dict[str, Any]],
    ) -> dict[str, Any]:

        results = []

        for scene in scenes:

            narration = scene.get("narration", "")

            analysis = self.analyze_narration(narration)

            results.append({
                "scene_id": scene.get("scene_id", "UNKNOWN"),
                **analysis,
            })

        return {
            "total_scenes_analyzed": len(results),
            "analysis_method": "rule_based",
            "results": results,
        }

    def save_analysis(
        self,
        data: dict[str, Any],
        output_path: str = "output/scene_intelligence.json",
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

    scenes = [
        {
            "scene_id": "SCENE_001",
            "narration": "सबसे पहले मंदिर की नींव तैयार की गई।"
        },
        {
            "scene_id": "SCENE_002",
            "narration": "इसके बाद मंदिर की वास्तुकला तैयार हुई।"
        },
        {
            "scene_id": "SCENE_003",
            "narration": "निर्माण स्थल पर भारी ट्रक पहुंचे।"
        }
    ]

    engine = SceneIntelligence()

    result = engine.analyze_scenes(scenes)

    engine.save_analysis(result)

    print(json.dumps(result, indent=4, ensure_ascii=False))
    print("\nScene intelligence analysis completed.")
