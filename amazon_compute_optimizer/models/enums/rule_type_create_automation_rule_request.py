from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleTypeCreateAutomationRuleRequest(str, Enum):
    """The type of rule. Only the management account or a delegated administrator can set the ruleType to be
    OrganizationRule."""

    ORGANIZATION_RULE = "OrganizationRule"
    ACCOUNT_RULE = "AccountRule"

    __str__ = str.__str__


RuleTypeCreateAutomationRuleRequestOrStr: TypeAlias = Annotated[
    RuleTypeCreateAutomationRuleRequest | str, open_enum_validator(RuleTypeCreateAutomationRuleRequest)
]
