from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleTypeListAutomationRulePreviewSummariesRequest(str, Enum):
    """The type of rule."""

    ORGANIZATION_RULE = "OrganizationRule"
    ACCOUNT_RULE = "AccountRule"

    __str__ = str.__str__


RuleTypeListAutomationRulePreviewSummariesRequestOrStr: TypeAlias = Annotated[
    RuleTypeListAutomationRulePreviewSummariesRequest | str,
    open_enum_validator(RuleTypeListAutomationRulePreviewSummariesRequest),
]
