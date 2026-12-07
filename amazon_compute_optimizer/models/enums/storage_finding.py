from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageFinding(str, Enum):
    """The finding classification of Amazon RDS DB instance storage. For more information about finding classifications,
    see Finding classifications for Aurora and RDS databases in the Compute Optimizer User Guide."""

    OPTIMIZED = "Optimized"
    UNDERPROVISIONED = "Underprovisioned"
    OVERPROVISIONED = "Overprovisioned"
    NOT_OPTIMIZED = "NotOptimized"

    __str__ = str.__str__


StorageFindingOrStr: TypeAlias = Annotated[StorageFinding | str, open_enum_validator(StorageFinding)]
