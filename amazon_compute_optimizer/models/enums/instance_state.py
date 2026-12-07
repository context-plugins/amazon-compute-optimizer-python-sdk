from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceState(str, Enum):
    """The state of the instance when the recommendation was generated."""

    PENDING = "pending"
    RUNNING = "running"
    SHUTTING_DOWN = "shutting-down"
    TERMINATED = "terminated"
    STOPPING = "stopping"
    STOPPED = "stopped"

    __str__ = str.__str__


InstanceStateOrStr: TypeAlias = Annotated[InstanceState | str, open_enum_validator(InstanceState)]
