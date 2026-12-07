from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApi(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_DELETE_RECOMMENDATION_PREFERENCES = "ComputeOptimizerService.DeleteRecommendationPreferences"

    __str__ = str.__str__


XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApi | str,
    open_enum_validator(XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApi),
]
