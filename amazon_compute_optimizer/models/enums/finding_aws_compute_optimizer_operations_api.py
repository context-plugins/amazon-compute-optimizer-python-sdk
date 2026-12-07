from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FindingAwsComputeOptimizerOperationsApi(str, Enum):
    """The finding classification of an idle resource."""

    IDLE = "Idle"
    UNATTACHED = "Unattached"
    UNUSED = "Unused"

    __str__ = str.__str__


FindingAwsComputeOptimizerOperationsApiOrStr: TypeAlias = Annotated[
    FindingAwsComputeOptimizerOperationsApi | str, open_enum_validator(FindingAwsComputeOptimizerOperationsApi)
]
