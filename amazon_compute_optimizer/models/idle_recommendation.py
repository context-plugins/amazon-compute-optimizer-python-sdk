from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.finding_aws_compute_optimizer_operations_api import FindingAwsComputeOptimizerOperationsApiOrStr
from .enums.resource_type_aws_compute_optimizer_operations_api import ResourceTypeAwsComputeOptimizerOperationsApiOrStr
from .idle_savings_opportunity import IdleSavingsOpportunity, IdleSavingsOpportunityDict
from .idle_savings_opportunity_after_discounts import (
    IdleSavingsOpportunityAfterDiscounts,
    IdleSavingsOpportunityAfterDiscountsDict,
)
from .idle_utilization_metric import IdleUtilizationMetric, IdleUtilizationMetricDict
from .tag_model import TagModel, TagModelDict


class IdleRecommendation(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The ARN of the current idle resource."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The unique identifier for the resource."""

    resource_type: Optional[ResourceTypeAwsComputeOptimizerOperationsApiOrStr] = Field(
        default=UNSET, alias="resourceType"
    )
    """The type of resource that is idle."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID of the idle resource."""

    finding: Optional[FindingAwsComputeOptimizerOperationsApiOrStr] = UNSET
    """The finding classification of an idle resource."""

    finding_description: Optional[str] = Field(default=UNSET, alias="findingDescription")
    """A summary of the findings for the resource."""

    savings_opportunity: Optional[IdleSavingsOpportunity] = Field(default=UNSET, alias="savingsOpportunity")
    savings_opportunity_after_discounts: Optional[IdleSavingsOpportunityAfterDiscounts] = Field(
        default=UNSET, alias="savingsOpportunityAfterDiscounts"
    )
    utilization_metrics: Optional[list[IdleUtilizationMetric]] = Field(default=UNSET, alias="utilizationMetrics")
    """An array of objects that describe the utilization metrics of the idle resource."""

    look_back_period_in_days: Optional[float] = Field(default=UNSET, alias="lookBackPeriodInDays")
    """The number of days the idle resource utilization metrics were analyzed."""

    last_refresh_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRefreshTimestamp")
    """The timestamp of when the idle resource recommendation was last generated."""

    tags: Optional[list[TagModel]] = UNSET
    """A list of tags assigned to your idle resource recommendations."""


class IdleRecommendationDict(TypedDict):
    resource_arn: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeAwsComputeOptimizerOperationsApiOrStr]
    account_id: NotRequired[str]
    finding: NotRequired[FindingAwsComputeOptimizerOperationsApiOrStr]
    finding_description: NotRequired[str]
    savings_opportunity: NotRequired[IdleSavingsOpportunityDict]
    savings_opportunity_after_discounts: NotRequired[IdleSavingsOpportunityAfterDiscountsDict]
    utilization_metrics: NotRequired[list[IdleUtilizationMetricDict]]
    look_back_period_in_days: NotRequired[float]
    last_refresh_timestamp: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
