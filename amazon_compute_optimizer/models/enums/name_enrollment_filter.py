from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameEnrollmentFilter(str, Enum):
    """The name of the filter. Specify Status to return accounts with a specific enrollment status (for example,
    Active)."""

    STATUS = "Status"

    __str__ = str.__str__


NameEnrollmentFilterOrStr: TypeAlias = Annotated[NameEnrollmentFilter | str, open_enum_validator(NameEnrollmentFilter)]
