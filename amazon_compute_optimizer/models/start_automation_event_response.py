from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event_status import EventStatusOrStr


class StartAutomationEventResponse(SdkBaseModel):
    recommended_action_id: Optional[str] = Field(default=UNSET, alias="recommendedActionId")
    """The ID of the recommended action being automated."""

    event_id: Optional[str] = Field(default=UNSET, alias="eventId")
    """The ID of the automation event."""

    event_status: Optional[EventStatusOrStr] = Field(default=UNSET, alias="eventStatus")
    """The current status of the automation event."""


class StartAutomationEventResponseDict(TypedDict):
    recommended_action_id: NotRequired[str]
    event_id: NotRequired[str]
    event_status: NotRequired[EventStatusOrStr]
