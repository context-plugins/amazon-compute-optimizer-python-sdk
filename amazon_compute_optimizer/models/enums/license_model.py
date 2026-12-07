from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LicenseModel(str, Enum):
    """The license type associated with the instance."""

    LICENSE_INCLUDED = "LicenseIncluded"
    BRING_YOUR_OWN_LICENSE = "BringYourOwnLicense"

    __str__ = str.__str__


LicenseModelOrStr: TypeAlias = Annotated[LicenseModel | str, open_enum_validator(LicenseModel)]
