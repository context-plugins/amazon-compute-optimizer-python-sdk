from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartAutomationEvent(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_START_AUTOMATION_EVENT = "ComputeOptimizerAutomationService.StartAutomationEvent"

    __str__ = str.__str__


XAmzTargetStartAutomationEventOrStr: TypeAlias = Annotated[
    XAmzTargetStartAutomationEvent | str, open_enum_validator(XAmzTargetStartAutomationEvent)
]
