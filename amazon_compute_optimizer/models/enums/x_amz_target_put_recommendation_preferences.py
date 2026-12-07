from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutRecommendationPreferences(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_PUT_RECOMMENDATION_PREFERENCES = "ComputeOptimizerService.PutRecommendationPreferences"

    __str__ = str.__str__


XAmzTargetPutRecommendationPreferencesOrStr: TypeAlias = Annotated[
    XAmzTargetPutRecommendationPreferences | str, open_enum_validator(XAmzTargetPutRecommendationPreferences)
]
