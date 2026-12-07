from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAutomationRulePreview(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_RULE_PREVIEW = "ComputeOptimizerAutomationService.ListAutomationRulePreview"

    __str__ = str.__str__


XAmzTargetListAutomationRulePreviewOrStr: TypeAlias = Annotated[
    XAmzTargetListAutomationRulePreview | str, open_enum_validator(XAmzTargetListAutomationRulePreview)
]
