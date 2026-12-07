from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aco_automation_tag import AcoAutomationTag, AcoAutomationTagDict
from .criteria import Criteria, CriteriaDict
from .enums.recommended_action_type import RecommendedActionTypeOrStr
from .enums.rule_type_create_automation_rule_response import RuleTypeCreateAutomationRuleResponseOrStr
from .enums.status_create_automation_rule_response import StatusCreateAutomationRuleResponseOrStr
from .organization_configuration import OrganizationConfiguration, OrganizationConfigurationDict
from .schedule import Schedule, ScheduleDict


class CreateAutomationRuleResponse(SdkBaseModel):
    rule_arn: Optional[str] = Field(default=UNSET, alias="ruleArn")
    """The Amazon Resource Name (ARN) of the created rule."""

    rule_id: Optional[str] = Field(default=UNSET, alias="ruleId")
    """The unique identifier of the created rule."""

    name: Optional[str] = UNSET
    """The name of the automation rule. Must be 1-128 characters long and contain only alphanumeric characters,
    underscores, and hyphens."""

    description: Optional[str] = UNSET
    """A description of the automation rule. Can be up to 1024 characters long and contain alphanumeric characters,
    underscores, hyphens, spaces, and certain special characters."""

    rule_type: Optional[RuleTypeCreateAutomationRuleResponseOrStr] = Field(default=UNSET, alias="ruleType")
    """The type of automation rule. Can be either OrganizationRule for organization-wide rules or AccountRule for
    account-specific rules."""

    rule_revision: Optional[int] = Field(default=UNSET, alias="ruleRevision")
    """The revision number of the automation rule. This is incremented each time the rule is updated."""

    organization_configuration: Optional[OrganizationConfiguration] = Field(
        default=UNSET, alias="organizationConfiguration"
    )
    priority: Optional[str] = UNSET
    """The priority level of the automation rule, used to determine execution order when multiple rules apply to the
    same resource."""

    recommended_action_types: Optional[list[RecommendedActionTypeOrStr]] = Field(
        default=UNSET, alias="recommendedActionTypes"
    )
    """List of recommended action types that this rule can execute, such as SnapshotAndDeleteUnattachedEbsVolume or
    UpgradeEbsVolumeType."""

    criteria: Optional[Criteria] = UNSET
    schedule: Optional[Schedule] = UNSET
    status: Optional[StatusCreateAutomationRuleResponseOrStr] = UNSET
    """The current status of the automation rule. Can be Active or Inactive."""

    tags: Optional[list[AcoAutomationTag]] = UNSET
    """A list of key-value pairs used to categorize and organize the automation rule. Maximum of 200 tags allowed."""

    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    """The timestamp when the automation rule was created."""


class CreateAutomationRuleResponseDict(TypedDict):
    rule_arn: NotRequired[str]
    rule_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    rule_type: NotRequired[RuleTypeCreateAutomationRuleResponseOrStr]
    rule_revision: NotRequired[int]
    organization_configuration: NotRequired[OrganizationConfigurationDict]
    priority: NotRequired[str]
    recommended_action_types: NotRequired[list[RecommendedActionTypeOrStr]]
    criteria: NotRequired[CriteriaDict]
    schedule: NotRequired[ScheduleDict]
    status: NotRequired[StatusCreateAutomationRuleResponseOrStr]
    tags: NotRequired[list[AcoAutomationTagDict]]
    created_timestamp: NotRequired[str]
