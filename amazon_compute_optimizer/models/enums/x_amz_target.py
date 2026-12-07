from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_ASSOCIATE_ACCOUNTS = "ComputeOptimizerAutomationService.AssociateAccounts"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
