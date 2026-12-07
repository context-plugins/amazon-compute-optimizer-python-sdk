from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetIdleRecommendations(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_GET_IDLE_RECOMMENDATIONS = "ComputeOptimizerService.GetIdleRecommendations"

    __str__ = str.__str__


XAmzTargetGetIdleRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetGetIdleRecommendations | str, open_enum_validator(XAmzTargetGetIdleRecommendations)
]
