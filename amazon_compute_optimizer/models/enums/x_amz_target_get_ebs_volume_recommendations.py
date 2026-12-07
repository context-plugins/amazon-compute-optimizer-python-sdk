from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEbsVolumeRecommendations(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_GET_EBS_VOLUME_RECOMMENDATIONS = "ComputeOptimizerService.GetEBSVolumeRecommendations"

    __str__ = str.__str__


XAmzTargetGetEbsVolumeRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetGetEbsVolumeRecommendations | str, open_enum_validator(XAmzTargetGetEbsVolumeRecommendations)
]
