from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetAutomationEventRequest(SdkBaseModel):
    event_id: str = Field(alias="eventId")
    """The ID of the automation event to retrieve."""


class GetAutomationEventRequestDict(TypedDict):
    event_id: str
