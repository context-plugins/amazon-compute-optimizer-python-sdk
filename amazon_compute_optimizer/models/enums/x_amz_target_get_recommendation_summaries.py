from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRecommendationSummaries(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_GET_RECOMMENDATION_SUMMARIES = "ComputeOptimizerService.GetRecommendationSummaries"

    __str__ = str.__str__


XAmzTargetGetRecommendationSummariesOrStr: TypeAlias = Annotated[
    XAmzTargetGetRecommendationSummaries | str, open_enum_validator(XAmzTargetGetRecommendationSummaries)
]
