from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventStatus(str, Enum):
    """The current status of the automation event."""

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


EventStatusOrStr: TypeAlias = Annotated[EventStatus | str, open_enum_validator(EventStatus)]
