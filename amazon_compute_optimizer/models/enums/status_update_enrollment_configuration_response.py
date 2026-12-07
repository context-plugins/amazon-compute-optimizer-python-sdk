from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateEnrollmentConfigurationResponse(str, Enum):
    """The updated enrollment status."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    PENDING = "Pending"
    FAILED = "Failed"

    __str__ = str.__str__


StatusUpdateEnrollmentConfigurationResponseOrStr: TypeAlias = Annotated[
    StatusUpdateEnrollmentConfigurationResponse | str, open_enum_validator(StatusUpdateEnrollmentConfigurationResponse)
]
