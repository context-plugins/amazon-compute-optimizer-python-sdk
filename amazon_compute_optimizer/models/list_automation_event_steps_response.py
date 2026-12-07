from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automation_event_step import AutomationEventStep, AutomationEventStepDict


class ListAutomationEventStepsResponse(SdkBaseModel):
    automation_event_steps: Optional[list[AutomationEventStep]] = Field(default=UNSET, alias="automationEventSteps")
    """The list of steps for the specified automation event."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination. If present, indicates there are more results available and can be used in subsequent
    requests."""


class ListAutomationEventStepsResponseDict(TypedDict):
    automation_event_steps: NotRequired[list[AutomationEventStepDict]]
    next_token: NotRequired[str]
