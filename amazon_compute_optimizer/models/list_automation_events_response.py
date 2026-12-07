from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automation_event import AutomationEvent, AutomationEventDict


class ListAutomationEventsResponse(SdkBaseModel):
    automation_events: Optional[list[AutomationEvent]] = Field(default=UNSET, alias="automationEvents")
    """The list of automation events that match the specified criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results."""


class ListAutomationEventsResponseDict(TypedDict):
    automation_events: NotRequired[list[AutomationEventDict]]
    next_token: NotRequired[str]
