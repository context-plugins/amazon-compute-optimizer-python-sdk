from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartAutomationEventRequest(SdkBaseModel):
    recommended_action_id: str = Field(alias="recommendedActionId")
    """The ID of the recommended action to automate."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64
    characters long and contain only alphanumeric characters, underscores, and hyphens."""


class StartAutomationEventRequestDict(TypedDict):
    recommended_action_id: str
    client_token: NotRequired[str]
