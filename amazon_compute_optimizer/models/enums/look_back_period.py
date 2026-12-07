from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LookBackPeriod(str, Enum):
    """The number of days the utilization metrics of the Amazon Web Services resource are analyzed."""

    DAYS_14 = "DAYS_14"
    DAYS_32 = "DAYS_32"
    DAYS_93 = "DAYS_93"

    __str__ = str.__str__


LookBackPeriodOrStr: TypeAlias = Annotated[LookBackPeriod | str, open_enum_validator(LookBackPeriod)]
