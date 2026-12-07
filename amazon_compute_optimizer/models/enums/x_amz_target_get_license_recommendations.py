from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLicenseRecommendations(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_GET_LICENSE_RECOMMENDATIONS = "ComputeOptimizerService.GetLicenseRecommendations"

    __str__ = str.__str__


XAmzTargetGetLicenseRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetGetLicenseRecommendations | str, open_enum_validator(XAmzTargetGetLicenseRecommendations)
]
