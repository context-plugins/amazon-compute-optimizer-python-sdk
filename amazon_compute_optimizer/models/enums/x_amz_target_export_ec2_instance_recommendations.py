from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExportEc2InstanceRecommendations(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_EXPORT_EC2_INSTANCE_RECOMMENDATIONS = "ComputeOptimizerService.ExportEC2InstanceRecommendations"

    __str__ = str.__str__


XAmzTargetExportEc2InstanceRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetExportEc2InstanceRecommendations | str, open_enum_validator(XAmzTargetExportEc2InstanceRecommendations)
]
