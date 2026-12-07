from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAutomationEventSummaries(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_EVENT_SUMMARIES = "ComputeOptimizerAutomationService.ListAutomationEventSummaries"

    __str__ = str.__str__


XAmzTargetListAutomationEventSummariesOrStr: TypeAlias = Annotated[
    XAmzTargetListAutomationEventSummaries | str, open_enum_validator(XAmzTargetListAutomationEventSummaries)
]
