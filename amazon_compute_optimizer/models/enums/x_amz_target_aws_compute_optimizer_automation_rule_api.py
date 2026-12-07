from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsComputeOptimizerAutomationRuleApi(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_CREATE_AUTOMATION_RULE = "ComputeOptimizerAutomationService.CreateAutomationRule"

    __str__ = str.__str__


XAmzTargetAwsComputeOptimizerAutomationRuleApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsComputeOptimizerAutomationRuleApi | str,
    open_enum_validator(XAmzTargetAwsComputeOptimizerAutomationRuleApi),
]
