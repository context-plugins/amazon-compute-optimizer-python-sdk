from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.organization_rule_mode import OrganizationRuleModeOrStr
from .enums.status_aws_compute_optimizer_operations_api import StatusAwsComputeOptimizerOperationsApiOrStr


class GetEnrollmentConfigurationResponse(SdkBaseModel):
    status: StatusAwsComputeOptimizerOperationsApiOrStr
    """The current enrollment status."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the current enrollment status."""

    organization_rule_mode: Optional[OrganizationRuleModeOrStr] = Field(default=UNSET, alias="organizationRuleMode")
    """Specifies whether the management account can create Automation rules that implement optimization actions for this
    account."""

    last_updated_timestamp: Optional[str] = Field(default=UNSET, alias="lastUpdatedTimestamp")
    """The timestamp of the last update to the enrollment configuration."""


class GetEnrollmentConfigurationResponseDict(TypedDict):
    status: StatusAwsComputeOptimizerOperationsApiOrStr
    status_reason: NotRequired[str]
    organization_rule_mode: NotRequired[OrganizationRuleModeOrStr]
    last_updated_timestamp: NotRequired[str]
