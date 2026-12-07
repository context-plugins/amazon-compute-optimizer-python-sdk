from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExportIdleRecommendations(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_EXPORT_IDLE_RECOMMENDATIONS = "ComputeOptimizerService.ExportIdleRecommendations"

    __str__ = str.__str__


XAmzTargetExportIdleRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetExportIdleRecommendations | str, open_enum_validator(XAmzTargetExportIdleRecommendations)
]
