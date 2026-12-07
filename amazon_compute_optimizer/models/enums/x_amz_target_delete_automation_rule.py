from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteAutomationRule(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_DELETE_AUTOMATION_RULE = "ComputeOptimizerAutomationService.DeleteAutomationRule"

    __str__ = str.__str__


XAmzTargetDeleteAutomationRuleOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteAutomationRule | str, open_enum_validator(XAmzTargetDeleteAutomationRule)
]
