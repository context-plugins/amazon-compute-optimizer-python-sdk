from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsComputeOptimizerAwsComputeOptimizerApi(str, Enum):
    """The account enrollment status."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    PENDING = "Pending"
    FAILED = "Failed"

    __str__ = str.__str__


StatusAwsComputeOptimizerAwsComputeOptimizerApiOrStr: TypeAlias = Annotated[
    StatusAwsComputeOptimizerAwsComputeOptimizerApi | str,
    open_enum_validator(StatusAwsComputeOptimizerAwsComputeOptimizerApi),
]
