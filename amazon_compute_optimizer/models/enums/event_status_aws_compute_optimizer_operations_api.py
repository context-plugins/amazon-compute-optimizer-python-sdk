from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventStatusAwsComputeOptimizerOperationsApi(str, Enum):
    """The current status of the rollback operation."""

    READY = "Ready"
    IN_PROGRESS = "InProgress"
    COMPLETE = "Complete"
    FAILED = "Failed"
    CANCELLED = "Cancelled"
    ROLLBACK_READY = "RollbackReady"
    ROLLBACK_IN_PROGRESS = "RollbackInProgress"
    ROLLBACK_COMPLETE = "RollbackComplete"
    ROLLBACK_FAILED = "RollbackFailed"

    __str__ = str.__str__


EventStatusAwsComputeOptimizerOperationsApiOrStr: TypeAlias = Annotated[
    EventStatusAwsComputeOptimizerOperationsApi | str, open_enum_validator(EventStatusAwsComputeOptimizerOperationsApi)
]
