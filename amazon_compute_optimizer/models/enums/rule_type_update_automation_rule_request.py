from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleTypeUpdateAutomationRuleRequest(str, Enum):
    """The updated type of automation rule. Can be either OrganizationRule for organization-wide rules or AccountRule
    for account-specific rules."""

    ORGANIZATION_RULE = "OrganizationRule"
    ACCOUNT_RULE = "AccountRule"

    __str__ = str.__str__


RuleTypeUpdateAutomationRuleRequestOrStr: TypeAlias = Annotated[
    RuleTypeUpdateAutomationRuleRequest | str, open_enum_validator(RuleTypeUpdateAutomationRuleRequest)
]
