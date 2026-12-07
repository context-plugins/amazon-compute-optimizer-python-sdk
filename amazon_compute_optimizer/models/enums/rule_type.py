from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleType(str, Enum):
    """The type of automation rule (OrganizationRule or AccountRule)."""

    ORGANIZATION_RULE = "OrganizationRule"
    ACCOUNT_RULE = "AccountRule"

    __str__ = str.__str__


RuleTypeOrStr: TypeAlias = Annotated[RuleType | str, open_enum_validator(RuleType)]
