from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleApplyOrder(str, Enum):
    """Specifies when organization rules should be applied relative to account rules."""

    BEFORE_ACCOUNT_RULES = "BeforeAccountRules"
    AFTER_ACCOUNT_RULES = "AfterAccountRules"

    __str__ = str.__str__


RuleApplyOrderOrStr: TypeAlias = Annotated[RuleApplyOrder | str, open_enum_validator(RuleApplyOrder)]
