from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FindingReasonCodeLambdaFunctionRecommendation(str, Enum):
    MEMORY_OVERPROVISIONED = "MemoryOverprovisioned"
    MEMORY_UNDERPROVISIONED = "MemoryUnderprovisioned"
    INSUFFICIENT_DATA = "InsufficientData"
    INCONCLUSIVE = "Inconclusive"

    __str__ = str.__str__


FindingReasonCodeLambdaFunctionRecommendationOrStr: TypeAlias = Annotated[
    FindingReasonCodeLambdaFunctionRecommendation | str,
    open_enum_validator(FindingReasonCodeLambdaFunctionRecommendation),
]
