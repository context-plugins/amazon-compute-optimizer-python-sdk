from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRecommendedActionSummaries(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_RECOMMENDED_ACTION_SUMMARIES = "ComputeOptimizerAutomationService.ListRecommendedActionSummaries"

    __str__ = str.__str__


XAmzTargetListRecommendedActionSummariesOrStr: TypeAlias = Annotated[
    XAmzTargetListRecommendedActionSummaries | str, open_enum_validator(XAmzTargetListRecommendedActionSummaries)
]
