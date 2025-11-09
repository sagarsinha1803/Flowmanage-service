
from abc import ABC, abstractmethod

class BaseTask(ABC):

    @abstractmethod
    def execute(self, context: dict):
        raise NotImplemented("Not implemented")