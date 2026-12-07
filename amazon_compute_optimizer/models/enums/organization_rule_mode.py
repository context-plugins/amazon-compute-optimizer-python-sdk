from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrganizationRuleMode(str, Enum):
    """Specifies whether the management account can create Automation rules that implement optimization actions for this
    account."""

    ANY_ALLOWED = "AnyAllowed"
    NONE_ALLOWED = "NoneAllowed"

    __str__ = str.__str__


OrganizationRuleModeOrStr: TypeAlias = Annotated[OrganizationRuleMode | str, open_enum_validator(OrganizationRuleMode)]
