from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_enrollment_filter import NameEnrollmentFilterOrStr


class EnrollmentFilter(SdkBaseModel):
    name: Optional[NameEnrollmentFilterOrStr] = UNSET
    """The name of the filter. Specify Status to return accounts with a specific enrollment status (for example,
    Active)."""

    values: Optional[list[str]] = UNSET
    """The value of the filter. The valid values are Active, Inactive, Pending, and Failed."""


class EnrollmentFilterDict(TypedDict):
    name: NotRequired[NameEnrollmentFilterOrStr]
    values: NotRequired[list[str]]
