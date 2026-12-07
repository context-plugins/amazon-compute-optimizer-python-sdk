from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .criteria import Criteria, CriteriaDict
from .enums.recommended_action_type import RecommendedActionTypeOrStr
from .enums.rule_type_update_automation_rule_response import RuleTypeUpdateAutomationRuleResponseOrStr
from .enums.status_update_automation_rule_response import StatusUpdateAutomationRuleResponseOrStr
from .organization_configuration import OrganizationConfiguration, OrganizationConfigurationDict
from .schedule import Schedule, ScheduleDict


class UpdateAutomationRuleResponse(SdkBaseModel):
    rule_arn: Optional[str] = Field(default=UNSET, alias="ruleArn")
    """The ARN of the updated rule."""

    rule_revision: Optional[int] = Field(default=UNSET, alias="ruleRevision")
    """The new revision number of the updated rule."""

    name: Optional[str] = UNSET
    """The updated name of the automation rule."""

    description: Optional[str] = UNSET
    """The updated description of the automation rule."""

    rule_type: Optional[RuleTypeUpdateAutomationRuleResponseOrStr] = Field(default=UNSET, alias="ruleType")
    """The updated type of automation rule."""

    organization_configuration: Optional[OrganizationConfiguration] = Field(
        default=UNSET, alias="organizationConfiguration"
    )
    priority: Optional[str] = UNSET
    """The updated priority level of the automation rule."""

    recommended_action_types: Optional[list[RecommendedActionTypeOrStr]] = Field(
        default=UNSET, alias="recommendedActionTypes"
    )
    """The updated list of recommended action types."""

    criteria: Optional[Criteria] = UNSET
    schedule: Optional[Schedule] = UNSET
    status: Optional[StatusUpdateAutomationRuleResponseOrStr] = UNSET
    """The updated status of the automation rule."""

    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    """The timestamp when the automation rule was originally created."""

    last_updated_timestamp: Optional[str] = Field(default=UNSET, alias="lastUpdatedTimestamp")
    """The timestamp when the automation rule was last updated."""


class UpdateAutomationRuleResponseDict(TypedDict):
    rule_arn: NotRequired[str]
    rule_revision: NotRequired[int]
    name: NotRequired[str]
    description: NotRequired[str]
    rule_type: NotRequired[RuleTypeUpdateAutomationRuleResponseOrStr]
    organization_configuration: NotRequired[OrganizationConfigurationDict]
    priority: NotRequired[str]
    recommended_action_types: NotRequired[list[RecommendedActionTypeOrStr]]
    criteria: NotRequired[CriteriaDict]
    schedule: NotRequired[ScheduleDict]
    status: NotRequired[StatusUpdateAutomationRuleResponseOrStr]
    created_timestamp: NotRequired[str]
    last_updated_timestamp: NotRequired[str]
