from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automation_rule import AutomationRule, AutomationRuleDict


class ListAutomationRulesResponse(SdkBaseModel):
    automation_rules: Optional[list[AutomationRule]] = Field(default=UNSET, alias="automationRules")
    """The list of automation rules that match the specified criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination. If present, indicates there are more results available and can be used in subsequent
    requests."""


class ListAutomationRulesResponseDict(TypedDict):
    automation_rules: NotRequired[list[AutomationRuleDict]]
    next_token: NotRequired[str]
