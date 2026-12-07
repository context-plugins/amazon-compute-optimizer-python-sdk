from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileFormatExportLicenseRecommendationsRequest(str, Enum):
    """The format of the export file. A CSV file is the only export format currently supported."""

    CSV = "Csv"

    __str__ = str.__str__


FileFormatExportLicenseRecommendationsRequestOrStr: TypeAlias = Annotated[
    FileFormatExportLicenseRecommendationsRequest | str,
    open_enum_validator(FileFormatExportLicenseRecommendationsRequest),
]
