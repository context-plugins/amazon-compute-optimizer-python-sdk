from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLambdaFunctionRecommendations(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_GET_LAMBDA_FUNCTION_RECOMMENDATIONS = "ComputeOptimizerService.GetLambdaFunctionRecommendations"

    __str__ = str.__str__


XAmzTargetGetLambdaFunctionRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetGetLambdaFunctionRecommendations | str, open_enum_validator(XAmzTargetGetLambdaFunctionRecommendations)
]
