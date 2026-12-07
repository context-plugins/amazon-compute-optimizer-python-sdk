from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .aco_automation_estimated_monthly_savings import (
    AcoAutomationEstimatedMonthlySavings,
    AcoAutomationEstimatedMonthlySavingsDict,
)


class RulePreviewTotal(SdkBaseModel):
    recommended_action_count: int = Field(alias="recommendedActionCount")
    """The total number of recommended actions matching the rule preview configuration."""

    estimated_monthly_savings: AcoAutomationEstimatedMonthlySavings = Field(alias="estimatedMonthlySavings")


class RulePreviewTotalDict(TypedDict):
    recommended_action_count: int
    estimated_monthly_savings: AcoAutomationEstimatedMonthlySavingsDict
