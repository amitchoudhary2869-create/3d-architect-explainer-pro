
from pathlib import Path

from core.project_pipeline import ProjectPipeline


ROOT = Path(__file__).resolve().parents[1]


def test_sample_documentary_pipeline():
    project_path = (
        ROOT / "templates" / "documentary_project.json"
    )

    pipeline = ProjectPipeline()
    report = pipeline.run(str(project_path))

    assert report["project_name"]
    assert report["total_scenes"] == 3
    assert report["production_status"] == "planning_completed"
    assert report["render_status"] == "not_rendered"

    for scene in report["scenes"]:
        assert scene["visual_prompt"]["positive_prompt"]
        assert scene["camera_plan"]["movement"]


def test_pipeline_saves_report(tmp_path):
    project_path = (
        ROOT / "templates" / "documentary_project.json"
    )

    pipeline = ProjectPipeline()
    report = pipeline.run(str(project_path))

    output_file = tmp_path / "report.json"

    pipeline.save_report(report, str(output_file))

    assert output_file.exists()
