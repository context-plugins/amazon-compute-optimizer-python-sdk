from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEc2InstanceRecommendations(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_GET_EC2_INSTANCE_RECOMMENDATIONS = "ComputeOptimizerService.GetEC2InstanceRecommendations"

    __str__ = str.__str__


XAmzTargetGetEc2InstanceRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetGetEc2InstanceRecommendations | str, open_enum_validator(XAmzTargetGetEc2InstanceRecommendations)
]
