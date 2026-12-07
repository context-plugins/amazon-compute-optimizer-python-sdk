from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateAutomationRuleRequest(str, Enum):
    """The updated status of the automation rule. Can be Active or Inactive."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


StatusUpdateAutomationRuleRequestOrStr: TypeAlias = Annotated[
    StatusUpdateAutomationRuleRequest | str, open_enum_validator(StatusUpdateAutomationRuleRequest)
]
