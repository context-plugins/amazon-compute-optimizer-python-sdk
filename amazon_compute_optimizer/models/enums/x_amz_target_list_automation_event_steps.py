from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAutomationEventSteps(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_EVENT_STEPS = "ComputeOptimizerAutomationService.ListAutomationEventSteps"

    __str__ = str.__str__


XAmzTargetListAutomationEventStepsOrStr: TypeAlias = Annotated[
    XAmzTargetListAutomationEventSteps | str, open_enum_validator(XAmzTargetListAutomationEventSteps)
]
