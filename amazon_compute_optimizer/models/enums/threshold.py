from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Threshold(str, Enum):
    """The threshold value used for the specified metric parameter. You can only specify the threshold value for CPU
    utilization."""

    P90 = "P90"
    P95 = "P95"
    P99_5 = "P99_5"

    __str__ = str.__str__


ThresholdOrStr: TypeAlias = Annotated[Threshold | str, open_enum_validator(Threshold)]
