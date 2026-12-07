from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aco_automation_tag import AcoAutomationTag, AcoAutomationTagDict
from .criteria import Criteria, CriteriaDict
from .enums.recommended_action_type import RecommendedActionTypeOrStr
from .enums.rule_type_get_automation_rule_response import RuleTypeGetAutomationRuleResponseOrStr
from .enums.status_aws_compute_optimizer_automation_rule_api import StatusAwsComputeOptimizerAutomationRuleApiOrStr
from .organization_configuration import OrganizationConfiguration, OrganizationConfigurationDict
from .schedule import Schedule, ScheduleDict


class GetAutomationRuleResponse(SdkBaseModel):
    rule_arn: Optional[str] = Field(default=UNSET, alias="ruleArn")
    """The Amazon Resource Name (ARN) of the automation rule."""

    rule_id: Optional[str] = Field(default=UNSET, alias="ruleId")
    """The unique identifier of the automation rule."""

    name: Optional[str] = UNSET
    """The name of the automation rule."""

    description: Optional[str] = UNSET
    """A description of the automation rule."""

    rule_type: Optional[RuleTypeGetAutomationRuleResponseOrStr] = Field(default=UNSET, alias="ruleType")
    """The type of automation rule."""

    rule_revision: Optional[int] = Field(default=UNSET, alias="ruleRevision")
    """The revision number of the automation rule."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The 12-digit Amazon Web Services account ID that owns this automation rule."""

    organization_configuration: Optional[OrganizationConfiguration] = Field(
        default=UNSET, alias="organizationConfiguration"
    )
    priority: Optional[str] = UNSET
    """A string representation of a decimal number between 0 and 1 (having up to 30 digits after the decimal point) that
    determines the priority of the rule."""

    recommended_action_types: Optional[list[RecommendedActionTypeOrStr]] = Field(
        default=UNSET, alias="recommendedActionTypes"
    )
    """List of recommended action types that this rule can execute."""

    criteria: Optional[Criteria] = UNSET
    schedule: Optional[Schedule] = UNSET
    status: Optional[StatusAwsComputeOptimizerAutomationRuleApiOrStr] = UNSET
    """The current status of the automation rule (Active or Inactive)."""

    tags: Optional[list[AcoAutomationTag]] = UNSET
    """The tags associated with the automation rule."""

    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    """The timestamp when the automation rule was created."""

    last_updated_timestamp: Optional[str] = Field(default=UNSET, alias="lastUpdatedTimestamp")
    """The timestamp when the automation rule was last updated."""


class GetAutomationRuleResponseDict(TypedDict):
    rule_arn: NotRequired[str]
    rule_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    rule_type: NotRequired[RuleTypeGetAutomationRuleResponseOrStr]
    rule_revision: NotRequired[int]
    account_id: NotRequired[str]
    organization_configuration: NotRequired[OrganizationConfigurationDict]
    priority: NotRequired[str]
    recommended_action_types: NotRequired[list[RecommendedActionTypeOrStr]]
    criteria: NotRequired[CriteriaDict]
    schedule: NotRequired[ScheduleDict]
    status: NotRequired[StatusAwsComputeOptimizerAutomationRuleApiOrStr]
    tags: NotRequired[list[AcoAutomationTagDict]]
    created_timestamp: NotRequired[str]
    last_updated_timestamp: NotRequired[str]
