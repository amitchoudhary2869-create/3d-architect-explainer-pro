
import json
from pathlib import Path

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]
SCHEMAS_DIR = ROOT / "schemas"


def load_json(path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def test_scene_schema_is_valid():
    schema = load_json(SCHEMAS_DIR / "scene.schema.json")
    Draft202012Validator.check_schema(schema)


def test_project_schema_is_valid():
    schema = load_json(SCHEMAS_DIR / "project.schema.json")
    Draft202012Validator.check_schema(schema)


def test_documentary_template_is_valid():
    project_schema = load_json(
        SCHEMAS_DIR / "project.schema.json"
    )

    scene_schema = load_json(
        SCHEMAS_DIR / "scene.schema.json"
    )

    template = load_json(
        ROOT / "templates" / "documentary_project.json"
    )

    validator = Draft202012Validator(
        project_schema,
        registry=None
    )

    errors = list(validator.iter_errors(template))

    assert not errors, "\n".join(
        error.message for error in errors
    )

    for scene in template["scenes"]:
        Draft202012Validator(scene_schema).validate(scene)


def test_invalid_scene_is_rejected():
    scene_schema = load_json(
        SCHEMAS_DIR / "scene.schema.json"
    )

    invalid_scene = {
        "scene_id": "scene_invalid",
        "start_time": -5,
        "end_time": 0,
        "narration": "",
        "visual_description": "Bad",
        "visual_type": "unknown",
        "camera": {},
        "aspect_ratio": "4:3"
    }

    validator = Draft202012Validator(scene_schema)

    assert list(validator.iter_errors(invalid_scene))
