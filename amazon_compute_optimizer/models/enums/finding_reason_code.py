from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FindingReasonCode(str, Enum):
    MEMORY_OVERPROVISIONED = "MemoryOverprovisioned"
    MEMORY_UNDERPROVISIONED = "MemoryUnderprovisioned"
    CPU_OVERPROVISIONED = "CPUOverprovisioned"
    CPU_UNDERPROVISIONED = "CPUUnderprovisioned"

    __str__ = str.__str__


FindingReasonCodeOrStr: TypeAlias = Annotated[FindingReasonCode | str, open_enum_validator(FindingReasonCode)]
