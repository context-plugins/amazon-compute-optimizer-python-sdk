from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExportEbsVolumeRecommendations(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_EXPORT_EBS_VOLUME_RECOMMENDATIONS = "ComputeOptimizerService.ExportEBSVolumeRecommendations"

    __str__ = str.__str__


XAmzTargetExportEbsVolumeRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetExportEbsVolumeRecommendations | str, open_enum_validator(XAmzTargetExportEbsVolumeRecommendations)
]
