from src.task_factory.base_task import BaseTask

class Task1(BaseTask):
    def execute(self, context: dict):
        print("Running Task 1")
        try:
            data = {
                "value": 10
            }
            # raise Exception("Simulated error in Task 1")
            return {
                "status": "success",
                "data": data
            }
        except Exception as e:
            return {
                "status": "failure",
                "error": f"Execution failed in Task 1. Err: {str(e)}"
            }
    