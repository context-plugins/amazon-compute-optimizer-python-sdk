from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileFormat(str, Enum):
    """The format of the export file. The only export file format currently supported is Csv."""

    CSV = "Csv"

    __str__ = str.__str__


FileFormatOrStr: TypeAlias = Annotated[FileFormat | str, open_enum_validator(FileFormat)]
