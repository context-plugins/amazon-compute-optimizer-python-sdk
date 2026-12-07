from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleTypeUpdateAutomationRuleResponse(str, Enum):
    """The updated type of automation rule."""

    ORGANIZATION_RULE = "OrganizationRule"
    ACCOUNT_RULE = "AccountRule"

    __str__ = str.__str__


RuleTypeUpdateAutomationRuleResponseOrStr: TypeAlias = Annotated[
    RuleTypeUpdateAutomationRuleResponse | str, open_enum_validator(RuleTypeUpdateAutomationRuleResponse)
]
