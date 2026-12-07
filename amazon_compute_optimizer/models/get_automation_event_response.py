from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aco_automation_estimated_monthly_savings import (
    AcoAutomationEstimatedMonthlySavings,
    AcoAutomationEstimatedMonthlySavingsDict,
)
from .enums.event_status import EventStatusOrStr
from .enums.event_type import EventTypeOrStr
from .enums.resource_type import ResourceTypeOrStr


class GetAutomationEventResponse(SdkBaseModel):
    event_id: Optional[str] = Field(default=UNSET, alias="eventId")
    """The ID of the automation event to retrieve."""

    event_description: Optional[str] = Field(default=UNSET, alias="eventDescription")
    """A description of the automation event."""

    event_type: Optional[EventTypeOrStr] = Field(default=UNSET, alias="eventType")
    """The type of automation event."""

    event_status: Optional[EventStatusOrStr] = Field(default=UNSET, alias="eventStatus")
    """The current status of the automation event."""

    event_status_reason: Optional[str] = Field(default=UNSET, alias="eventStatusReason")
    """The reason for the current event status."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource affected by the automation event."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The ID of the resource affected by the automation event."""

    recommended_action_id: Optional[str] = Field(default=UNSET, alias="recommendedActionId")
    """The ID of the recommended action associated with this automation event."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID associated with the automation event."""

    region: Optional[str] = UNSET
    """The Amazon Web Services Region where the automation event occurred."""

    rule_id: Optional[str] = Field(default=UNSET, alias="ruleId")
    """The ID of the automation rule that triggered this event."""

    resource_type: Optional[ResourceTypeOrStr] = Field(default=UNSET, alias="resourceType")
    """The type of resource affected by the automation event."""

    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    """The timestamp when the automation event was created."""

    completed_timestamp: Optional[str] = Field(default=UNSET, alias="completedTimestamp")
    """The timestamp when the automation event completed."""

    estimated_monthly_savings: Optional[AcoAutomationEstimatedMonthlySavings] = Field(
        default=UNSET, alias="estimatedMonthlySavings"
    )


class GetAutomationEventResponseDict(TypedDict):
    event_id: NotRequired[str]
    event_description: NotRequired[str]
    event_type: NotRequired[EventTypeOrStr]
    event_status: NotRequired[EventStatusOrStr]
    event_status_reason: NotRequired[str]
    resource_arn: NotRequired[str]
    resource_id: NotRequired[str]
    recommended_action_id: NotRequired[str]
    account_id: NotRequired[str]
    region: NotRequired[str]
    rule_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeOrStr]
    created_timestamp: NotRequired[str]
    completed_timestamp: NotRequired[str]
    estimated_monthly_savings: NotRequired[AcoAutomationEstimatedMonthlySavingsDict]
