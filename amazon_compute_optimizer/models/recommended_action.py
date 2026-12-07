from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aco_automation_estimated_monthly_savings import (
    AcoAutomationEstimatedMonthlySavings,
    AcoAutomationEstimatedMonthlySavingsDict,
)
from .aco_automation_tag import AcoAutomationTag, AcoAutomationTagDict
from .enums.recommended_action_type_recommended_action import RecommendedActionTypeRecommendedActionOrStr
from .enums.resource_type_without_ec2_instance import ResourceTypeWithoutEc2InstanceOrStr
from .resource_details import ResourceDetails, ResourceDetailsDict


class RecommendedAction(SdkBaseModel):
    recommended_action_id: Optional[str] = Field(default=UNSET, alias="recommendedActionId")
    """The unique identifier of the recommended action."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource that the recommendation applies to."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The ID of the resource that the recommendation applies to."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID that owns the resource."""

    region: Optional[str] = UNSET
    """The Amazon Web Services Region where the resource is located."""

    resource_type: Optional[ResourceTypeWithoutEc2InstanceOrStr] = Field(default=UNSET, alias="resourceType")
    """The type of resource being evaluated."""

    look_back_period_in_days: Optional[int] = Field(default=UNSET, alias="lookBackPeriodInDays")
    """The number of days of historical data used to generate the recommendation."""

    recommended_action_type: Optional[RecommendedActionTypeRecommendedActionOrStr] = Field(
        default=UNSET, alias="recommendedActionType"
    )
    """The type of action being recommended."""

    current_resource_summary: Optional[str] = Field(default=UNSET, alias="currentResourceSummary")
    """A summary of the resource's current configuration."""

    current_resource_details: Optional[ResourceDetails] = Field(default=UNSET, alias="currentResourceDetails")
    """Exactly one member is set."""

    recommended_resource_summary: Optional[str] = Field(default=UNSET, alias="recommendedResourceSummary")
    """A summary of the resource's recommended configuration."""

    recommended_resource_details: Optional[ResourceDetails] = Field(default=UNSET, alias="recommendedResourceDetails")
    """Exactly one member is set."""

    restart_needed: Optional[bool] = Field(default=UNSET, alias="restartNeeded")
    """Indicates whether implementing the recommended action requires a resource restart."""

    estimated_monthly_savings: Optional[AcoAutomationEstimatedMonthlySavings] = Field(
        default=UNSET, alias="estimatedMonthlySavings"
    )
    resource_tags: Optional[list[AcoAutomationTag]] = Field(default=UNSET, alias="resourceTags")
    """The tags associated with the resource."""


class RecommendedActionDict(TypedDict):
    recommended_action_id: NotRequired[str]
    resource_arn: NotRequired[str]
    resource_id: NotRequired[str]
    account_id: NotRequired[str]
    region: NotRequired[str]
    resource_type: NotRequired[ResourceTypeWithoutEc2InstanceOrStr]
    look_back_period_in_days: NotRequired[int]
    recommended_action_type: NotRequired[RecommendedActionTypeRecommendedActionOrStr]
    current_resource_summary: NotRequired[str]
    current_resource_details: NotRequired[ResourceDetailsDict]
    recommended_resource_summary: NotRequired[str]
    recommended_resource_details: NotRequired[ResourceDetailsDict]
    restart_needed: NotRequired[bool]
    estimated_monthly_savings: NotRequired[AcoAutomationEstimatedMonthlySavingsDict]
    resource_tags: NotRequired[list[AcoAutomationTagDict]]
