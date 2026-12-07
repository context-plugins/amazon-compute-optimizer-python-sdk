from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAutomationRules(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_RULES = "ComputeOptimizerAutomationService.ListAutomationRules"

    __str__ = str.__str__


XAmzTargetListAutomationRulesOrStr: TypeAlias = Annotated[
    XAmzTargetListAutomationRules | str, open_enum_validator(XAmzTargetListAutomationRules)
]
