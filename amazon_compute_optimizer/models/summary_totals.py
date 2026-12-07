from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aco_automation_estimated_monthly_savings import (
    AcoAutomationEstimatedMonthlySavings,
    AcoAutomationEstimatedMonthlySavingsDict,
)


class SummaryTotals(SdkBaseModel):
    automation_event_count: Optional[int] = Field(default=UNSET, alias="automationEventCount")
    """The total number of automation events in this summary group."""

    estimated_monthly_savings: Optional[AcoAutomationEstimatedMonthlySavings] = Field(
        default=UNSET, alias="estimatedMonthlySavings"
    )


class SummaryTotalsDict(TypedDict):
    automation_event_count: NotRequired[int]
    estimated_monthly_savings: NotRequired[AcoAutomationEstimatedMonthlySavingsDict]
