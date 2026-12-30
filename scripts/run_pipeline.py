
import argparse
import sys
from pathlib import Path

from core.project_pipeline import ProjectPipeline


def main():
    parser = argparse.ArgumentParser(
        description="3D Architect Explainer PRO"
    )

    parser.add_argument(
        "--project",
        required=True,
        help="Path to documentary project JSON"
    )

    parser.add_argument(
        "--output",
        default="output/production_report.json",
        help="Path to save production report"
    )

    args = parser.parse_args()

    try:
        pipeline = ProjectPipeline()

        print("Loading documentary project...")

        report = pipeline.run(args.project)

        pipeline.save_report(
            report,
            args.output
        )

        print("\nProduction planning completed!")
        print(f"Project: {report['project_name']}")
        print(f"Scenes: {report['total_scenes']}")
        print(f"Report saved: {args.output}")

    except Exception as error:
        print(f"\nPipeline failed: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
