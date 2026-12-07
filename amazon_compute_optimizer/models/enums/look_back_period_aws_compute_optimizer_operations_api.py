from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LookBackPeriodAwsComputeOptimizerOperationsApi(str, Enum):
    """The number of days the utilization metrics of the DB instance are analyzed."""

    DAYS_14 = "DAYS_14"
    DAYS_32 = "DAYS_32"
    DAYS_93 = "DAYS_93"

    __str__ = str.__str__


LookBackPeriodAwsComputeOptimizerOperationsApiOrStr: TypeAlias = Annotated[
    LookBackPeriodAwsComputeOptimizerOperationsApi | str,
    open_enum_validator(LookBackPeriodAwsComputeOptimizerOperationsApi),
]
