from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAutomationRule(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_GET_AUTOMATION_RULE = "ComputeOptimizerAutomationService.GetAutomationRule"

    __str__ = str.__str__


XAmzTargetGetAutomationRuleOrStr: TypeAlias = Annotated[
    XAmzTargetGetAutomationRule | str, open_enum_validator(XAmzTargetGetAutomationRule)
]
