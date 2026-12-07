from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsComputeOptimizerAutomationEventApi(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_GET_AUTOMATION_EVENT = "ComputeOptimizerAutomationService.GetAutomationEvent"

    __str__ = str.__str__


XAmzTargetAwsComputeOptimizerAutomationEventApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsComputeOptimizerAutomationEventApi | str,
    open_enum_validator(XAmzTargetAwsComputeOptimizerAutomationEventApi),
]
