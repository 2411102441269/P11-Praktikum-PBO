from abc import ABC, abstractmethod

class ValidatorInterface(ABC):
    @abstractmethod
    def validate(self, student, course):
        pass
