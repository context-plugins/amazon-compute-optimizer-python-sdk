from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FindingEcsServiceRecommendation(str, Enum):
    """The finding classification of an Amazon ECS service. Findings for Amazon ECS services include: Underprovisioned —
    When Compute Optimizer detects that there’s not enough memory or CPU, an Amazon ECS service is considered
    under-provisioned. An under-provisioned service might result in poor application performance. Overprovisioned — When
    Compute Optimizer detects that there’s excessive memory or CPU, an Amazon ECS service is considered
    over-provisioned. An over-provisioned service might result in additional infrastructure costs. Optimized — When both
    the CPU and memory of your Amazon ECS service"""

    OPTIMIZED = "Optimized"
    UNDERPROVISIONED = "Underprovisioned"
    OVERPROVISIONED = "Overprovisioned"

    __str__ = str.__str__


FindingEcsServiceRecommendationOrStr: TypeAlias = Annotated[
    FindingEcsServiceRecommendation | str, open_enum_validator(FindingEcsServiceRecommendation)
]
