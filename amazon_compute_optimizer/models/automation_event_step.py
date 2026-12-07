from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aco_automation_estimated_monthly_savings import (
    AcoAutomationEstimatedMonthlySavings,
    AcoAutomationEstimatedMonthlySavingsDict,
)
from .enums.step_status import StepStatusOrStr
from .enums.step_type import StepTypeOrStr


class AutomationEventStep(SdkBaseModel):
    event_id: Optional[str] = Field(default=UNSET, alias="eventId")
    """The ID of the automation event this step belongs to."""

    step_id: Optional[str] = Field(default=UNSET, alias="stepId")
    """The unique identifier for this step."""

    step_type: Optional[StepTypeOrStr] = Field(default=UNSET, alias="stepType")
    """The type of step."""

    step_status: Optional[StepStatusOrStr] = Field(default=UNSET, alias="stepStatus")
    """The current status of the step."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The unique identifier of the resource being acted upon in this step."""

    start_timestamp: Optional[str] = Field(default=UNSET, alias="startTimestamp")
    """The timestamp when this automation event step started execution."""

    completed_timestamp: Optional[str] = Field(default=UNSET, alias="completedTimestamp")
    """The timestamp when this automation event step completed execution."""

    estimated_monthly_savings: Optional[AcoAutomationEstimatedMonthlySavings] = Field(
        default=UNSET, alias="estimatedMonthlySavings"
    )


class AutomationEventStepDict(TypedDict):
    event_id: NotRequired[str]
    step_id: NotRequired[str]
    step_type: NotRequired[StepTypeOrStr]
    step_status: NotRequired[StepStatusOrStr]
    resource_id: NotRequired[str]
    start_timestamp: NotRequired[str]
    completed_timestamp: NotRequired[str]
    estimated_monthly_savings: NotRequired[AcoAutomationEstimatedMonthlySavingsDict]
