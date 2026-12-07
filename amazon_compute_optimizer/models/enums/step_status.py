from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StepStatus(str, Enum):
    """The current status of the step."""

    READY = "Ready"
    IN_PROGRESS = "InProgress"
    COMPLETE = "Complete"
    FAILED = "Failed"

    __str__ = str.__str__


StepStatusOrStr: TypeAlias = Annotated[StepStatus | str, open_enum_validator(StepStatus)]
