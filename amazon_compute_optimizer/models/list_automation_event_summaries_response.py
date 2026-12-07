from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automation_event_summary import AutomationEventSummary, AutomationEventSummaryDict


class ListAutomationEventSummariesResponse(SdkBaseModel):
    automation_event_summaries: Optional[list[AutomationEventSummary]] = Field(
        default=UNSET, alias="automationEventSummaries"
    )
    """The list of automation event summaries that match the specified criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination. If present, indicates there are more results available and can be used in subsequent
    requests."""


class ListAutomationEventSummariesResponseDict(TypedDict):
    automation_event_summaries: NotRequired[list[AutomationEventSummaryDict]]
    next_token: NotRequired[str]
