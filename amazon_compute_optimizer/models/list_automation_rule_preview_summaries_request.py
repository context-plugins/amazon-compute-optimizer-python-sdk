from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .criteria import Criteria, CriteriaDict
from .enums.recommended_action_type import RecommendedActionTypeOrStr
from .enums.rule_type_list_automation_rule_preview_summaries_request import (
    RuleTypeListAutomationRulePreviewSummariesRequestOrStr,
)
from .organization_scope import OrganizationScope, OrganizationScopeDict


class ListAutomationRulePreviewSummariesRequest(SdkBaseModel):
    rule_type: RuleTypeListAutomationRulePreviewSummariesRequestOrStr = Field(alias="ruleType")
    """The type of rule."""

    organization_scope: Optional[OrganizationScope] = Field(default=UNSET, alias="organizationScope")
    recommended_action_types: list[RecommendedActionTypeOrStr] = Field(alias="recommendedActionTypes")
    """The types of recommended actions to include in the preview."""

    criteria: Optional[Criteria] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of automation rule preview summaries to return in a single response. Valid range is 1-1000."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination to retrieve the next set of results when the response is truncated."""


class ListAutomationRulePreviewSummariesRequestDict(TypedDict):
    rule_type: RuleTypeListAutomationRulePreviewSummariesRequestOrStr
    organization_scope: NotRequired[OrganizationScopeDict]
    recommended_action_types: list[RecommendedActionTypeOrStr]
    criteria: NotRequired[CriteriaDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
