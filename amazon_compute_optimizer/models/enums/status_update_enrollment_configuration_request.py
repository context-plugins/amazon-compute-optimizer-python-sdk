from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateEnrollmentConfigurationRequest(str, Enum):
    """The desired enrollment status. Active - Enables the Automation feature for your account. Inactive - Disables the
    Automation feature for your account and stops all of your automation rules. If you opt in again later, all rules
    will be inactive, and you must enable the rules you want to run. You must wait at least 24 hours after opting out to
    opt in again. The Pending and Failed options cannot be used to update the enrollment status of an account. They are
    returned in the response of a request to update the enrollment status of an account. If you are a member account,
    your account must be disass"""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    PENDING = "Pending"
    FAILED = "Failed"

    __str__ = str.__str__


StatusUpdateEnrollmentConfigurationRequestOrStr: TypeAlias = Annotated[
    StatusUpdateEnrollmentConfigurationRequest | str, open_enum_validator(StatusUpdateEnrollmentConfigurationRequest)
]
