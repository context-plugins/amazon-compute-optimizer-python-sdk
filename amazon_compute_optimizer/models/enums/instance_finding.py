from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceFinding(str, Enum):
    """The finding classification of an Amazon Aurora and RDS DB instance. For more information about finding
    classifications, see Finding classifications for Aurora and RDS databases in the Compute Optimizer User Guide."""

    OPTIMIZED = "Optimized"
    UNDERPROVISIONED = "Underprovisioned"
    OVERPROVISIONED = "Overprovisioned"

    __str__ = str.__str__


InstanceFindingOrStr: TypeAlias = Annotated[InstanceFinding | str, open_enum_validator(InstanceFinding)]
