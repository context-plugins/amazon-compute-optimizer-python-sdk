from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LicenseEditionLicenseRecommendationOption(str, Enum):
    """The recommended edition of the license for the application that runs on the instance."""

    ENTERPRISE = "Enterprise"
    STANDARD = "Standard"
    FREE = "Free"
    NO_LICENSE_EDITION_FOUND = "NoLicenseEditionFound"

    __str__ = str.__str__


LicenseEditionLicenseRecommendationOptionOrStr: TypeAlias = Annotated[
    LicenseEditionLicenseRecommendationOption | str, open_enum_validator(LicenseEditionLicenseRecommendationOption)
]
