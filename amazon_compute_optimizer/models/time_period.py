from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TimePeriod(SdkBaseModel):
    start_time_inclusive: Optional[str] = Field(default=UNSET, alias="startTimeInclusive")
    """The start time of the period, inclusive. Events at or after this time are included."""

    end_time_exclusive: Optional[str] = Field(default=UNSET, alias="endTimeExclusive")
    """The end time of the period, exclusive. Events before this time are included."""


class TimePeriodDict(TypedDict):
    start_time_inclusive: NotRequired[str]
    end_time_exclusive: NotRequired[str]
