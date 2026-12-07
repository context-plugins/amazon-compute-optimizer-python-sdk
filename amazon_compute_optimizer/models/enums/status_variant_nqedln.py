from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantNqedln(str, Enum):
    """The enrollment status of the account."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    PENDING = "Pending"
    FAILED = "Failed"

    __str__ = str.__str__


StatusVariantNqedlnOrStr: TypeAlias = Annotated[StatusVariantNqedln | str, open_enum_validator(StatusVariantNqedln)]
