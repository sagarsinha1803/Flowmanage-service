from src.task_factory.base_task import BaseTask

class Task3(BaseTask):
    def execute(self, context: dict):
        print("Running Task 3")
        try:
            stored_value = context["task2"]["data"]["proccessed_value"]
            print("stored_value:", stored_value)
            return {
                "status": "success",
                "message": "Data stored successfully in Task 3"
            }
        except Exception as e:
            return {
                "status": "failure",
                "error": f"Storing failed in Task 3. Err: {str(e)}"
            }
        