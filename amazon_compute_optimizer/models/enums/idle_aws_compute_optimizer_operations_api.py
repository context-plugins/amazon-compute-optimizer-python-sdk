from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdleAwsComputeOptimizerOperationsApi(str, Enum):
    """This indicates if the DB instance is idle or not."""

    TRUE = "True"
    FALSE = "False"

    __str__ = str.__str__


IdleAwsComputeOptimizerOperationsApiOrStr: TypeAlias = Annotated[
    IdleAwsComputeOptimizerOperationsApi | str, open_enum_validator(IdleAwsComputeOptimizerOperationsApi)
]
