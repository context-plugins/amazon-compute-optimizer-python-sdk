from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsComputeOptimizerAutomationRuleApi(str, Enum):
    """The current status of the automation rule (Active or Inactive)."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


StatusAwsComputeOptimizerAutomationRuleApiOrStr: TypeAlias = Annotated[
    StatusAwsComputeOptimizerAutomationRuleApi | str, open_enum_validator(StatusAwsComputeOptimizerAutomationRuleApi)
]
