from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automation_event_filter import AutomationEventFilter, AutomationEventFilterDict


class ListAutomationEventSummariesRequest(SdkBaseModel):
    filters: Optional[list[AutomationEventFilter]] = UNSET
    """The filters to apply to the list of automation event summaries."""

    start_date_inclusive: Optional[str] = Field(default=UNSET, alias="startDateInclusive")
    """The start date for filtering automation event summaries, inclusive. Events created on or after this date will be
    included."""

    end_date_exclusive: Optional[str] = Field(default=UNSET, alias="endDateExclusive")
    """The end date for filtering automation event summaries, exclusive. Events created before this date will be
    included."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of automation event summaries to return in a single response. Valid range is 1-1000."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination to retrieve the next set of results when the response is truncated."""


class ListAutomationEventSummariesRequestDict(TypedDict):
    filters: NotRequired[list[AutomationEventFilterDict]]
    start_date_inclusive: NotRequired[str]
    end_date_exclusive: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
