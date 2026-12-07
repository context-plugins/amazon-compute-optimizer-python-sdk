from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Finding(str, Enum):
    """The finding classification of the Auto Scaling group. Findings for Auto Scaling groups include: NotOptimized —An
    Auto Scaling group is considered not optimized when Compute Optimizer identifies a recommendation that can provide
    better performance for your workload. Optimized —An Auto Scaling group is considered optimized when Compute
    Optimizer determines that the group is correctly provisioned to run your workload based on the chosen instance type.
    For optimized resources, Compute Optimizer might recommend a new generation instance type."""

    UNDERPROVISIONED = "Underprovisioned"
    OVERPROVISIONED = "Overprovisioned"
    OPTIMIZED = "Optimized"
    NOT_OPTIMIZED = "NotOptimized"

    __str__ = str.__str__


FindingOrStr: TypeAlias = Annotated[Finding | str, open_enum_validator(Finding)]
