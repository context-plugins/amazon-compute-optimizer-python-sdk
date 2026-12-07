from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAutomationEventStepsRequest(SdkBaseModel):
    event_id: str = Field(alias="eventId")
    """The ID of the automation event."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of automation event steps to return in a single response. Valid range is 1-1000."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination to retrieve the next set of results when the response is truncated."""


class ListAutomationEventStepsRequestDict(TypedDict):
    event_id: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
