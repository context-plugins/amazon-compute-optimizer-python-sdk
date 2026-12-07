from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreateAutomationRuleRequest(str, Enum):
    """The status of the rule"""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


StatusCreateAutomationRuleRequestOrStr: TypeAlias = Annotated[
    StatusCreateAutomationRuleRequest | str, open_enum_validator(StatusCreateAutomationRuleRequest)
]
