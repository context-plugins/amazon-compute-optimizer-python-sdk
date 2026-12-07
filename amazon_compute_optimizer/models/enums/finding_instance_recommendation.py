from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FindingInstanceRecommendation(str, Enum):
    """The finding classification of the instance. Findings for instances include: Underprovisioned —An instance is
    considered under-provisioned when at least one specification of your instance, such as CPU, memory, or network, does
    not meet the performance requirements of your workload. Under-provisioned instances may lead to poor application
    performance. Overprovisioned —An instance is considered over-provisioned when at least one specification of your
    instance, such as CPU, memory, or network, can be sized down while still meeting the performance requirements of
    your workload, and no specification"""

    UNDERPROVISIONED = "Underprovisioned"
    OVERPROVISIONED = "Overprovisioned"
    OPTIMIZED = "Optimized"
    NOT_OPTIMIZED = "NotOptimized"

    __str__ = str.__str__


FindingInstanceRecommendationOrStr: TypeAlias = Annotated[
    FindingInstanceRecommendation | str, open_enum_validator(FindingInstanceRecommendation)
]
