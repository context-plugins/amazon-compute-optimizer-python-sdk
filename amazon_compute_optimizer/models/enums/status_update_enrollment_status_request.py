from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateEnrollmentStatusRequest(str, Enum):
    """The new enrollment status of the account. The following status options are available: Active - Opts in your
    account to the Compute Optimizer service. Compute Optimizer begins analyzing the configuration and utilization
    metrics of your Amazon Web Services resources after you opt in. For more information, see Metrics analyzed by
    Compute Optimizer in the Compute Optimizer User Guide. Inactive - Opts out your account from the Compute Optimizer
    service. Your account's recommendations and related metrics data will be deleted from Compute Optimizer after you
    opt out. The Pending and Failed options ca"""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    PENDING = "Pending"
    FAILED = "Failed"

    __str__ = str.__str__


StatusUpdateEnrollmentStatusRequestOrStr: TypeAlias = Annotated[
    StatusUpdateEnrollmentStatusRequest | str, open_enum_validator(StatusUpdateEnrollmentStatusRequest)
]
