from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.finding_license_recommendation import FindingLicenseRecommendationOrStr
from .enums.finding_reason_code_aws_compute_optimizer_operations_api import (
    FindingReasonCodeAwsComputeOptimizerOperationsApiOrStr,
)
from .license_configuration import LicenseConfiguration, LicenseConfigurationDict
from .license_recommendation_option import LicenseRecommendationOption, LicenseRecommendationOptionDict
from .tag_model import TagModel, TagModelDict


class LicenseRecommendation(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The ARN that identifies the Amazon EC2 instance."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID of the license."""

    current_license_configuration: Optional[LicenseConfiguration] = Field(
        default=UNSET, alias="currentLicenseConfiguration"
    )
    lookback_period_in_days: Optional[float] = Field(default=UNSET, alias="lookbackPeriodInDays")
    """The number of days for which utilization metrics were analyzed for an instance that runs on a license."""

    last_refresh_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRefreshTimestamp")
    """The timestamp of when the license recommendation was last generated."""

    finding: Optional[FindingLicenseRecommendationOrStr] = UNSET
    """The finding classification for an instance that runs on a license. Findings include: InsufficentMetrics — When
    Compute Optimizer detects that your CloudWatch Application Insights isn't enabled or is enabled with insufficient
    permissions. NotOptimized — When Compute Optimizer detects that your EC2 infrastructure isn't using any of the SQL
    server license features you're paying for, a license is considered not optimized. Optimized — When Compute Optimizer
    detects that all specifications of your license meet the performance requirements of your workload."""

    finding_reason_codes: Optional[list[FindingReasonCodeAwsComputeOptimizerOperationsApiOrStr]] = Field(
        default=UNSET, alias="findingReasonCodes"
    )
    """The reason for the finding classification for an instance that runs on a license. Finding reason codes include:
    Optimized — All specifications of your license meet the performance requirements of your workload.
    LicenseOverprovisioned — A license is considered over-provisioned when your license can be downgraded while still
    meeting the performance requirements of your workload. InvalidCloudwatchApplicationInsights — CloudWatch Application
    Insights isn't configured properly. CloudwatchApplicationInsightsError — There is a CloudWatch Application Insights
    error."""

    license_recommendation_options: Optional[list[LicenseRecommendationOption]] = Field(
        default=UNSET, alias="licenseRecommendationOptions"
    )
    """An array of objects that describe the license recommendation options."""

    tags: Optional[list[TagModel]] = UNSET
    """A list of tags assigned to an EC2 instance."""


class LicenseRecommendationDict(TypedDict):
    resource_arn: NotRequired[str]
    account_id: NotRequired[str]
    current_license_configuration: NotRequired[LicenseConfigurationDict]
    lookback_period_in_days: NotRequired[float]
    last_refresh_timestamp: NotRequired[RFC3339DateTime]
    finding: NotRequired[FindingLicenseRecommendationOrStr]
    finding_reason_codes: NotRequired[list[FindingReasonCodeAwsComputeOptimizerOperationsApiOrStr]]
    license_recommendation_options: NotRequired[list[LicenseRecommendationOptionDict]]
    tags: NotRequired[list[TagModelDict]]
