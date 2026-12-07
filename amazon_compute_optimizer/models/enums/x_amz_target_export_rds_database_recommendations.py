from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExportRdsDatabaseRecommendations(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_EXPORT_RDS_DATABASE_RECOMMENDATIONS = "ComputeOptimizerService.ExportRDSDatabaseRecommendations"

    __str__ = str.__str__


XAmzTargetExportRdsDatabaseRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetExportRdsDatabaseRecommendations | str, open_enum_validator(XAmzTargetExportRdsDatabaseRecommendations)
]
