from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event_status_aws_compute_optimizer_operations_api import EventStatusAwsComputeOptimizerOperationsApiOrStr


class RollbackAutomationEventResponse(SdkBaseModel):
    event_id: Optional[str] = Field(default=UNSET, alias="eventId")
    """The ID of the automation event being rolled back."""

    event_status: Optional[EventStatusAwsComputeOptimizerOperationsApiOrStr] = Field(default=UNSET, alias="eventStatus")
    """The current status of the rollback operation."""


class RollbackAutomationEventResponseDict(TypedDict):
    event_id: NotRequired[str]
    event_status: NotRequired[EventStatusAwsComputeOptimizerOperationsApiOrStr]
