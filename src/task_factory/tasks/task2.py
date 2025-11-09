from src.task_factory.base_task import BaseTask

class Task2(BaseTask):
    def execute(self, context: dict):
        print("Running Task 2")
        try:
            proccessed_value = context["task1"]["data"]["value"] * 2
            return {
                "status": "success",
                "data": {
                    "proccessed_value": proccessed_value
                }
            }
        except Exception as e:
            return {
                "status": "failure",
                "error": f"Processing failed in Task 2. Err: {str(e)}"
            }