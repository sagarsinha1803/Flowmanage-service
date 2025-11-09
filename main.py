from fastapi import FastAPI
from typing import List, Optional
from pydantic import BaseModel, Field
from src.flow_manager import FlowManager

app = FastAPI()

class TaskModel(BaseModel):
    name: str = Field(..., description="Task name")
    description: Optional[str] = Field(None, description="Task description")

class ConditionModel(BaseModel):
    name: str = Field(..., description="Condition name")
    description: Optional[str] = Field(None, description="Condition description")
    source_task: str = Field(..., description="Task that produces the outcome")
    outcome: str = Field(..., description="Outcome to evaluate (e.g. 'success')")
    target_task_success: Optional[str] = Field(None, description="Next task on success")
    target_task_failure: Optional[str] = Field(None, description="Next task on failure")

class FlowModel(BaseModel):
    id: str = Field(..., description="Flow identifier")
    name: str = Field(..., description="Flow name")
    start_task: str = Field(..., description="Name of the start task")
    tasks: List[TaskModel] = Field(..., description="List of tasks in the flow")
    conditions: Optional[List[ConditionModel]] = Field(None, description="List of flow conditions")

class FlowManagerRequest(BaseModel):
    flow: FlowModel

    model_config = {
        "json_schema_extra": {
            "example": {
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
        }
    }

@app.post("/execute_flow/")
async def execute_flow(flow_Config: FlowManagerRequest):
    flow_manager = FlowManager(flow_Config.dict())
    result = flow_manager.execute_flows()
    return result