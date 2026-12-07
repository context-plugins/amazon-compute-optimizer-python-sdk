from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automation_event_filter import AutomationEventFilter, AutomationEventFilterDict


class ListAutomationEventsRequest(SdkBaseModel):
    filters: Optional[list[AutomationEventFilter]] = UNSET
    """The filters to apply to the list of automation events."""

    start_time_inclusive: Optional[str] = Field(default=UNSET, alias="startTimeInclusive")
    """The start of the time range to query for events."""

    end_time_exclusive: Optional[str] = Field(default=UNSET, alias="endTimeExclusive")
    """The end of the time range to query for events."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next page of results."""


class ListAutomationEventsRequestDict(TypedDict):
    filters: NotRequired[list[AutomationEventFilterDict]]
    start_time_inclusive: NotRequired[str]
    end_time_exclusive: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
