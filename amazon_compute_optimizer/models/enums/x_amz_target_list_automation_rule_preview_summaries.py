from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAutomationRulePreviewSummaries(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_RULE_PREVIEW_SUMMARIES = "ComputeOptimizerAutomationService.ListAutomationRulePreviewSummaries"

    __str__ = str.__str__


XAmzTargetListAutomationRulePreviewSummariesOrStr: TypeAlias = Annotated[
    XAmzTargetListAutomationRulePreviewSummaries | str,
    open_enum_validator(XAmzTargetListAutomationRulePreviewSummaries),
]
