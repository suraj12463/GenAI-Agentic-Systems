from genai_agentic_systems.planner import TaskPlanner


def test_task_planner_plan() -> None:
    planner = TaskPlanner()
    tasks = planner.plan("collect data and write summary and validate output")
    assert len(tasks) == 3
    assert tasks[0]["step"] == 1


def test_task_planner_summarize() -> None:
    planner = TaskPlanner()
    tasks = [{"step": 1, "instruction": "collect data"}]
    assert planner.summarize(tasks) == "collect data"
