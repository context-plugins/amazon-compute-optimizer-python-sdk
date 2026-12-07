from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_enrollment_status import AccountEnrollmentStatus, AccountEnrollmentStatusDict


class GetEnrollmentStatusesForOrganizationResponse(SdkBaseModel):
    account_enrollment_statuses: Optional[list[AccountEnrollmentStatus]] = Field(
        default=UNSET, alias="accountEnrollmentStatuses"
    )
    """An array of objects that describe the enrollment statuses of organization member accounts."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to advance to the next page of account enrollment statuses. This value is null when there are no
    more pages of account enrollment statuses to return."""


class GetEnrollmentStatusesForOrganizationResponseDict(TypedDict):
    account_enrollment_statuses: NotRequired[list[AccountEnrollmentStatusDict]]
    next_token: NotRequired[str]
