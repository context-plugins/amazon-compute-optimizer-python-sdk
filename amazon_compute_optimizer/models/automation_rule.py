from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.recommended_action_type import RecommendedActionTypeOrStr
from .enums.rule_type import RuleTypeOrStr
from .enums.status_aws_compute_optimizer_automation_rule_api import StatusAwsComputeOptimizerAutomationRuleApiOrStr
from .organization_configuration import OrganizationConfiguration, OrganizationConfigurationDict
from .schedule import Schedule, ScheduleDict


class AutomationRule(SdkBaseModel):
    rule_arn: Optional[str] = Field(default=UNSET, alias="ruleArn")
    """The Amazon Resource Name (ARN) of the automation rule."""

    rule_id: Optional[str] = Field(default=UNSET, alias="ruleId")
    """The unique identifier of the automation rule."""

    name: Optional[str] = UNSET
    """The name of the automation rule."""

    description: Optional[str] = UNSET
    """A description of the automation rule."""

    rule_type: Optional[RuleTypeOrStr] = Field(default=UNSET, alias="ruleType")
    """The type of automation rule (OrganizationRule or AccountRule)."""

    rule_revision: Optional[int] = Field(default=UNSET, alias="ruleRevision")
    """The revision number of the automation rule."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The 12-digit Amazon Web Services account ID that owns this automation rule."""

    organization_configuration: Optional[OrganizationConfiguration] = Field(
        default=UNSET, alias="organizationConfiguration"
    )
    priority: Optional[str] = UNSET
    """A string representation of a decimal number between 0 and 1 (having up to 30 digits after the decimal point) that
    determines the priority of the rule. When multiple rules match the same recommended action, Compute Optimizer
    assigns the action to the rule with the lowest priority value (highest priority), even if that rule is scheduled to
    run later than other matching rules."""

    recommended_action_types: Optional[list[RecommendedActionTypeOrStr]] = Field(
        default=UNSET, alias="recommendedActionTypes"
    )
    """List of recommended action types that this rule can execute."""

    schedule: Optional[Schedule] = UNSET
    status: Optional[StatusAwsComputeOptimizerAutomationRuleApiOrStr] = UNSET
    """The current status of the automation rule (Active or Inactive)."""

    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    """The timestamp when the automation rule was created."""

    last_updated_timestamp: Optional[str] = Field(default=UNSET, alias="lastUpdatedTimestamp")
    """The timestamp when the automation rule was last updated."""


class AutomationRuleDict(TypedDict):
    rule_arn: NotRequired[str]
    rule_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    rule_type: NotRequired[RuleTypeOrStr]
    rule_revision: NotRequired[int]
    account_id: NotRequired[str]
    organization_configuration: NotRequired[OrganizationConfigurationDict]
    priority: NotRequired[str]
    recommended_action_types: NotRequired[list[RecommendedActionTypeOrStr]]
    schedule: NotRequired[ScheduleDict]
    status: NotRequired[StatusAwsComputeOptimizerAutomationRuleApiOrStr]
    created_timestamp: NotRequired[str]
    last_updated_timestamp: NotRequired[str]
