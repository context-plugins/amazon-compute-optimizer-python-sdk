from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LicenseName(str, Enum):
    """The name of the license for the application that runs on the instance."""

    SQL_SERVER = "SQLServer"

    __str__ = str.__str__


LicenseNameOrStr: TypeAlias = Annotated[LicenseName | str, open_enum_validator(LicenseName)]
