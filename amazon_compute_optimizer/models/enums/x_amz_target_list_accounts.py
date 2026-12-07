from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAccounts(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_ACCOUNTS = "ComputeOptimizerAutomationService.ListAccounts"

    __str__ = str.__str__


XAmzTargetListAccountsOrStr: TypeAlias = Annotated[
    XAmzTargetListAccounts | str, open_enum_validator(XAmzTargetListAccounts)
]
