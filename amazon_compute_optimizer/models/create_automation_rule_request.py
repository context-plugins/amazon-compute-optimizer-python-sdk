from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aco_automation_tag import AcoAutomationTag, AcoAutomationTagDict
from .criteria import Criteria, CriteriaDict
from .enums.recommended_action_type import RecommendedActionTypeOrStr
from .enums.rule_type_create_automation_rule_request import RuleTypeCreateAutomationRuleRequestOrStr
from .enums.status_create_automation_rule_request import StatusCreateAutomationRuleRequestOrStr
from .organization_configuration import OrganizationConfiguration, OrganizationConfigurationDict
from .schedule import Schedule, ScheduleDict


class CreateAutomationRuleRequest(SdkBaseModel):
    name: str
    """The name of the automation rule."""

    description: Optional[str] = UNSET
    """A description of the automation rule."""

    rule_type: RuleTypeCreateAutomationRuleRequestOrStr = Field(alias="ruleType")
    """The type of rule. Only the management account or a delegated administrator can set the ruleType to be
    OrganizationRule."""

    organization_configuration: Optional[OrganizationConfiguration] = Field(
        default=UNSET, alias="organizationConfiguration"
    )
    priority: Optional[str] = UNSET
    """A string representation of a decimal number between 0 and 1 (having up to 30 digits after the decimal point) that
    determines the priority of the rule. When multiple rules match the same recommended action, Compute Optimizer
    assigns the action to the rule with the lowest priority value (highest priority), even if that rule is scheduled to
    run later than other matching rules."""

    recommended_action_types: list[RecommendedActionTypeOrStr] = Field(alias="recommendedActionTypes")
    """The types of recommended actions this rule will automate."""

    criteria: Optional[Criteria] = UNSET
    schedule: Schedule
    status: StatusCreateAutomationRuleRequestOrStr
    """The status of the rule"""

    tags: Optional[list[AcoAutomationTag]] = UNSET
    """The tags to associate with the rule."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique identifier to ensure idempotency of the request."""


class CreateAutomationRuleRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    rule_type: RuleTypeCreateAutomationRuleRequestOrStr
    organization_configuration: NotRequired[OrganizationConfigurationDict]
    priority: NotRequired[str]
    recommended_action_types: list[RecommendedActionTypeOrStr]
    criteria: NotRequired[CriteriaDict]
    schedule: ScheduleDict
    status: StatusCreateAutomationRuleRequestOrStr
    tags: NotRequired[list[AcoAutomationTagDict]]
    client_token: NotRequired[str]
