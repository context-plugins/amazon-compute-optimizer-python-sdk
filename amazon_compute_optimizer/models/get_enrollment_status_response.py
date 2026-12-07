from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_variant_nqedln import StatusVariantNqedlnOrStr


class GetEnrollmentStatusResponse(SdkBaseModel):
    status: Optional[StatusVariantNqedlnOrStr] = UNSET
    """The enrollment status of the account."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the enrollment status of the account. For example, an account might show a status of Pending
    because member accounts of an organization require more time to be enrolled in the service."""

    member_accounts_enrolled: Optional[bool] = Field(default=UNSET, alias="memberAccountsEnrolled")
    """Confirms the enrollment status of member accounts of the organization, if the account is a management account of
    an organization."""

    last_updated_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedTimestamp")
    """The Unix epoch timestamp, in seconds, of when the account enrollment status was last updated."""

    number_of_member_accounts_opted_in: Optional[int] = Field(default=UNSET, alias="numberOfMemberAccountsOptedIn")
    """The count of organization member accounts that are opted in to the service, if your account is an organization
    management account."""


class GetEnrollmentStatusResponseDict(TypedDict):
    status: NotRequired[StatusVariantNqedlnOrStr]
    status_reason: NotRequired[str]
    member_accounts_enrolled: NotRequired[bool]
    last_updated_timestamp: NotRequired[RFC3339DateTime]
    number_of_member_accounts_opted_in: NotRequired[int]
