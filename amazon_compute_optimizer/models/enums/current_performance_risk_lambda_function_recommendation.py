from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrentPerformanceRiskLambdaFunctionRecommendation(str, Enum):
    """The risk of the current Lambda function not meeting the performance needs of its workloads. The higher the risk,
    the more likely the current Lambda function requires more memory."""

    VERY_LOW = "VeryLow"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

    __str__ = str.__str__


CurrentPerformanceRiskLambdaFunctionRecommendationOrStr: TypeAlias = Annotated[
    CurrentPerformanceRiskLambdaFunctionRecommendation | str,
    open_enum_validator(CurrentPerformanceRiskLambdaFunctionRecommendation),
]
