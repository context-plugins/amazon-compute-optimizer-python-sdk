from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRecommendationPreferences(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_GET_RECOMMENDATION_PREFERENCES = "ComputeOptimizerService.GetRecommendationPreferences"

    __str__ = str.__str__


XAmzTargetGetRecommendationPreferencesOrStr: TypeAlias = Annotated[
    XAmzTargetGetRecommendationPreferences | str, open_enum_validator(XAmzTargetGetRecommendationPreferences)
]
