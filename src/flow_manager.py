from src.task_factory.task_factory import TaskFactory

class FlowManager:

    def __init__(self, flow_config):
        self.flow = flow_config.get("flow")
        self.tasks = {
            task['name']: task for task in self.flow.get("tasks", None)
        }
        self.conditions = {
            condition['source_task']: condition for condition in self.flow.get("conditions", None)
        }
        self.task_context = {}
        self.tasks_factory = TaskFactory()

    def execute_flows(self):
        curr_task = self.flow.get("start_task", None)
        while curr_task and curr_task != 'end':
            task_obj = self.tasks_factory.get_task(curr_task)
            res = task_obj.execute(self.task_context)
            self.task_context[curr_task] = res
            condition = self.conditions.get(curr_task, None)
            if condition:
                if res and res['status'] == condition.get("outcome"):
                    curr_task = condition.get("target_task_success")
                else:
                    curr_task = condition.get("target_task_failure")
            else:
                break
        return self.task_context
    
if __name__ == "__main__":
    config = {
        "flow": {
            "id": "flow123",
            "name": "Data processing flow",
            "start_task": "task1",
            "tasks": [
                {
                    "name": "task1",
                    "description": "Fetch data"
                },
                {
                    "name": "task2",
                    "description": "Process data"
                },
                {
                    "name": "task3",
                    "description": "Store data"
                }
            ],
            "conditions": [
                {
                    "name": "condition_task1_result",
                    "description": "Evaluate the result of task1. If successful, proceed to task2; otherwise, end the flow.",
                    "source_task": "task1",
                    "outcome": "success",
                    "target_task_success": "task2",
                    "target_task_failure": "end"
                },
                {
                    "name": "condition_task2_result",
                    "description": "Evaluate the result of task2. If successful, proceed to task3; otherwise, end the flow.",
                    "source_task": "task2",
                    "outcome": "success",
                    "target_task_success": "task3",
                    "target_task_failure": "end"
                }
            ]
        }
    }

    flowManager = FlowManager(config)
    result = flowManager.execute_flows(config)
