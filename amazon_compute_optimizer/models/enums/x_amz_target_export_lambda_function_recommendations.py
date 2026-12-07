from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExportLambdaFunctionRecommendations(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_EXPORT_LAMBDA_FUNCTION_RECOMMENDATIONS = "ComputeOptimizerService.ExportLambdaFunctionRecommendations"

    __str__ = str.__str__


XAmzTargetExportLambdaFunctionRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetExportLambdaFunctionRecommendations | str,
    open_enum_validator(XAmzTargetExportLambdaFunctionRecommendations),
]
