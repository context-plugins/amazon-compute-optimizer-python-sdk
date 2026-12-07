from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAutomationEvents(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_EVENTS = "ComputeOptimizerAutomationService.ListAutomationEvents"

    __str__ = str.__str__


XAmzTargetListAutomationEventsOrStr: TypeAlias = Annotated[
    XAmzTargetListAutomationEvents | str, open_enum_validator(XAmzTargetListAutomationEvents)
]
