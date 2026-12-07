from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameReasonCodeSummary(str, Enum):
    """The name of the finding reason code."""

    MEMORY_OVERPROVISIONED = "MemoryOverprovisioned"
    MEMORY_UNDERPROVISIONED = "MemoryUnderprovisioned"

    __str__ = str.__str__


NameReasonCodeSummaryOrStr: TypeAlias = Annotated[
    NameReasonCodeSummary | str, open_enum_validator(NameReasonCodeSummary)
]
