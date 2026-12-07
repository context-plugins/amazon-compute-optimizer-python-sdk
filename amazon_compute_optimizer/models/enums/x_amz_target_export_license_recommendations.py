from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExportLicenseRecommendations(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_EXPORT_LICENSE_RECOMMENDATIONS = "ComputeOptimizerService.ExportLicenseRecommendations"

    __str__ = str.__str__


XAmzTargetExportLicenseRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetExportLicenseRecommendations | str, open_enum_validator(XAmzTargetExportLicenseRecommendations)
]
