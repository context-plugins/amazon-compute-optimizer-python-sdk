from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRdsDatabaseRecommendations(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_GET_RDS_DATABASE_RECOMMENDATIONS = "ComputeOptimizerService.GetRDSDatabaseRecommendations"

    __str__ = str.__str__


XAmzTargetGetRdsDatabaseRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetGetRdsDatabaseRecommendations | str, open_enum_validator(XAmzTargetGetRdsDatabaseRecommendations)
]
