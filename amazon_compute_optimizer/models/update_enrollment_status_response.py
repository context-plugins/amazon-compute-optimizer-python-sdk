from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_nqedln import StatusVariantNqedlnOrStr


class UpdateEnrollmentStatusResponse(SdkBaseModel):
    status: Optional[StatusVariantNqedlnOrStr] = UNSET
    """The enrollment status of the account."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the enrollment status of the account. For example, an account might show a status of Pending
    because member accounts of an organization require more time to be enrolled in the service."""


class UpdateEnrollmentStatusResponseDict(TypedDict):
    status: NotRequired[StatusVariantNqedlnOrStr]
    status_reason: NotRequired[str]
