from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsComputeOptimizerOperationsApi(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_ROLLBACK_AUTOMATION_EVENT = "ComputeOptimizerAutomationService.RollbackAutomationEvent"

    __str__ = str.__str__


XAmzTargetAwsComputeOptimizerOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsComputeOptimizerOperationsApi | str, open_enum_validator(XAmzTargetAwsComputeOptimizerOperationsApi)
]
