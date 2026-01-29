"""Main entry point for FFmpeg Video Analysis project."""

import argparse
import sys

from . import config
from .task1_info_extractor import run_task1_extraction
from .task1_gop_analyzer import run_gop_analysis
from .task1_report import save_summary_report
from .task2_mv_visualizer import run_task2
from .task3_rotating_rect import run_task3


def run_task1() -> None:
    """Run complete Task 1: video information extraction."""
    print("\n" + "=" * 50)
    print("TASK 1: Video Information Extraction")
    print("=" * 50)

    # Extract metadata
    metadata = run_task1_extraction()

    # Analyze GOP structure
    gop_analysis = run_gop_analysis()

    # Generate summary report
    save_summary_report(metadata, gop_analysis)

    print("\nTask 1 complete!")


def run_all_tasks() -> None:
    """Run all tasks sequentially."""
    print("\n" + "#" * 60)
    print("FFmpeg Video Analysis - Running All Tasks")
    print("#" * 60)
    print(f"\nInput video: {config.INPUT_VIDEO}")

    # Verify input exists
    if not config.INPUT_VIDEO.exists():
        print(f"ERROR: Input video not found: {config.INPUT_VIDEO}")
        sys.exit(1)

    # Run tasks
    run_task1()
    run_task2()
    run_task3()

    print("\n" + "#" * 60)
    print("ALL TASKS COMPLETE")
    print("#" * 60)
    print(f"\nOutput files:")
    print(f"  Task 1: {config.VIDEO_INFO_DIR}")
    print(f"  Task 2: {config.MOTION_VECTORS_DIR}")
    print(f"  Task 3: {config.ROTATING_RECT_DIR}")


def main() -> None:
    """Parse arguments and run selected tasks."""
    parser = argparse.ArgumentParser(
        description="FFmpeg Video Analysis: Extract info, visualize MVs, add overlay"
    )
    parser.add_argument(
        "--task",
        type=int,
        choices=[1, 2, 3],
        help="Run specific task (1, 2, or 3). If not specified, runs all tasks."
    )
    args = parser.parse_args()

    if args.task == 1:
        run_task1()
    elif args.task == 2:
        run_task2()
    elif args.task == 3:
        run_task3()
    else:
        run_all_tasks()


if __name__ == "__main__":
    main()
