from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .criteria import Criteria, CriteriaDict
from .enums.recommended_action_type import RecommendedActionTypeOrStr
from .enums.rule_type_update_automation_rule_request import RuleTypeUpdateAutomationRuleRequestOrStr
from .enums.status_update_automation_rule_request import StatusUpdateAutomationRuleRequestOrStr
from .organization_configuration import OrganizationConfiguration, OrganizationConfigurationDict
from .schedule import Schedule, ScheduleDict


class UpdateAutomationRuleRequest(SdkBaseModel):
    rule_arn: str = Field(alias="ruleArn")
    """The ARN of the rule to update."""

    rule_revision: int = Field(alias="ruleRevision")
    """The revision number of the rule to update."""

    name: Optional[str] = UNSET
    """The updated name of the automation rule. Must be 1-128 characters long and contain only alphanumeric characters,
    underscores, and hyphens."""

    description: Optional[str] = UNSET
    """The updated description of the automation rule. Can be up to 1024 characters long and contain alphanumeric
    characters, underscores, hyphens, spaces, and certain special characters."""

    rule_type: Optional[RuleTypeUpdateAutomationRuleRequestOrStr] = Field(default=UNSET, alias="ruleType")
    """The updated type of automation rule. Can be either OrganizationRule for organization-wide rules or AccountRule
    for account-specific rules."""

    organization_configuration: Optional[OrganizationConfiguration] = Field(
        default=UNSET, alias="organizationConfiguration"
    )
    priority: Optional[str] = UNSET
    """The updated priority level of the automation rule, used to determine execution order when multiple rules apply to
    the same resource."""

    recommended_action_types: Optional[list[RecommendedActionTypeOrStr]] = Field(
        default=UNSET, alias="recommendedActionTypes"
    )
    """Updated list of recommended action types that this rule can execute, such as SnapshotAndDeleteUnattachedEbsVolume
    or UpgradeEbsVolumeType."""

    criteria: Optional[Criteria] = UNSET
    schedule: Optional[Schedule] = UNSET
    status: Optional[StatusUpdateAutomationRuleRequestOrStr] = UNSET
    """The updated status of the automation rule. Can be Active or Inactive."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64
    characters long and contain only alphanumeric characters, underscores, and hyphens."""


class UpdateAutomationRuleRequestDict(TypedDict):
    rule_arn: str
    rule_revision: int
    name: NotRequired[str]
    description: NotRequired[str]
    rule_type: NotRequired[RuleTypeUpdateAutomationRuleRequestOrStr]
    organization_configuration: NotRequired[OrganizationConfigurationDict]
    priority: NotRequired[str]
    recommended_action_types: NotRequired[list[RecommendedActionTypeOrStr]]
    criteria: NotRequired[CriteriaDict]
    schedule: NotRequired[ScheduleDict]
    status: NotRequired[StatusUpdateAutomationRuleRequestOrStr]
    client_token: NotRequired[str]
