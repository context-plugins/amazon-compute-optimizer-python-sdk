from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsComputeOptimizerOperationsApi(str, Enum):
    """The current enrollment status."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    PENDING = "Pending"
    FAILED = "Failed"

    __str__ = str.__str__


StatusAwsComputeOptimizerOperationsApiOrStr: TypeAlias = Annotated[
    StatusAwsComputeOptimizerOperationsApi | str, open_enum_validator(StatusAwsComputeOptimizerOperationsApi)
]
