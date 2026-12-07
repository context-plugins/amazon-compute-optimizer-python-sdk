from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateAutomationRuleResponse(str, Enum):
    """The updated status of the automation rule."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


StatusUpdateAutomationRuleResponseOrStr: TypeAlias = Annotated[
    StatusUpdateAutomationRuleResponse | str, open_enum_validator(StatusUpdateAutomationRuleResponse)
]
