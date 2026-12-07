from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemorySizeConfiguration(SdkBaseModel):
    memory: Optional[int] = UNSET
    """The amount of memory in the container."""

    memory_reservation: Optional[int] = Field(default=UNSET, alias="memoryReservation")
    """The limit of memory reserve for the container."""


class MemorySizeConfigurationDict(TypedDict):
    memory: NotRequired[int]
    memory_reservation: NotRequired[int]
