from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateAccounts(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_DISASSOCIATE_ACCOUNTS = "ComputeOptimizerAutomationService.DisassociateAccounts"

    __str__ = str.__str__


XAmzTargetDisassociateAccountsOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateAccounts | str, open_enum_validator(XAmzTargetDisassociateAccounts)
]
