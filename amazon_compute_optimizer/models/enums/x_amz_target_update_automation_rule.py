from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateAutomationRule(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_UPDATE_AUTOMATION_RULE = "ComputeOptimizerAutomationService.UpdateAutomationRule"

    __str__ = str.__str__


XAmzTargetUpdateAutomationRuleOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateAutomationRule | str, open_enum_validator(XAmzTargetUpdateAutomationRule)
]
