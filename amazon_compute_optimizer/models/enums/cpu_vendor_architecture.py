from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CpuVendorArchitecture(str, Enum):
    AWS_ARM64 = "AWS_ARM64"
    CURRENT = "CURRENT"

    __str__ = str.__str__


CpuVendorArchitectureOrStr: TypeAlias = Annotated[
    CpuVendorArchitecture | str, open_enum_validator(CpuVendorArchitecture)
]
