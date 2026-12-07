from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FindingLambdaFunctionRecommendation(str, Enum):
    """The finding classification of the function. Findings for functions include: Optimized — The function is correctly
    provisioned to run your workload based on its current configuration and its utilization history. This finding
    classification does not include finding reason codes. NotOptimized — The function is performing at a higher level
    (over-provisioned) or at a lower level (under-provisioned) than required for your workload because its current
    configuration is not optimal. Over-provisioned resources might lead to unnecessary infrastructure cost, and
    under-provisioned resources might lead to p"""

    OPTIMIZED = "Optimized"
    NOT_OPTIMIZED = "NotOptimized"
    UNAVAILABLE = "Unavailable"

    __str__ = str.__str__


FindingLambdaFunctionRecommendationOrStr: TypeAlias = Annotated[
    FindingLambdaFunctionRecommendation | str, open_enum_validator(FindingLambdaFunctionRecommendation)
]
