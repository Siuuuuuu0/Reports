from abc import ABC, abstractmethod

from app.models import StudentRecord


class BaseReport(ABC):
    name: str

    @property
    @abstractmethod
    def headers(self) -> list[str]:
        raise NotImplementedError

    @abstractmethod
    def build(self, records: list[StudentRecord]) -> list[list[object]]:
        raise NotImplementedError