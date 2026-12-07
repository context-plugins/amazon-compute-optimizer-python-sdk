from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEffectiveRecommendationPreferences(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_GET_EFFECTIVE_RECOMMENDATION_PREFERENCES = "ComputeOptimizerService.GetEffectiveRecommendationPreferences"

    __str__ = str.__str__


XAmzTargetGetEffectiveRecommendationPreferencesOrStr: TypeAlias = Annotated[
    XAmzTargetGetEffectiveRecommendationPreferences | str,
    open_enum_validator(XAmzTargetGetEffectiveRecommendationPreferences),
]
