from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreateAutomationRuleResponse(str, Enum):
    """The current status of the automation rule. Can be Active or Inactive."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


StatusCreateAutomationRuleResponseOrStr: TypeAlias = Annotated[
    StatusCreateAutomationRuleResponse | str, open_enum_validator(StatusCreateAutomationRuleResponse)
]
