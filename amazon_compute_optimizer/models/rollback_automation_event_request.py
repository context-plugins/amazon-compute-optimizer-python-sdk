from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RollbackAutomationEventRequest(SdkBaseModel):
    event_id: str = Field(alias="eventId")
    """The ID of the automation event to roll back."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64
    characters long and contain only alphanumeric characters, underscores, and hyphens."""


class RollbackAutomationEventRequestDict(TypedDict):
    event_id: str
    client_token: NotRequired[str]
