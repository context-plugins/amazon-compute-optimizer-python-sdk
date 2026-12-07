from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileFormatExportEcsServiceRecommendationsRequest(str, Enum):
    """The format of the export file. The CSV file is the only export file format currently supported."""

    CSV = "Csv"

    __str__ = str.__str__


FileFormatExportEcsServiceRecommendationsRequestOrStr: TypeAlias = Annotated[
    FileFormatExportEcsServiceRecommendationsRequest | str,
    open_enum_validator(FileFormatExportEcsServiceRecommendationsRequest),
]
