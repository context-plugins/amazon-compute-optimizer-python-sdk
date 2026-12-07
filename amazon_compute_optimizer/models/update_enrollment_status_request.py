from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_update_enrollment_status_request import StatusUpdateEnrollmentStatusRequestOrStr


class UpdateEnrollmentStatusRequest(SdkBaseModel):
    status: StatusUpdateEnrollmentStatusRequestOrStr
    """The new enrollment status of the account. The following status options are available: Active - Opts in your
    account to the Compute Optimizer service. Compute Optimizer begins analyzing the configuration and utilization
    metrics of your Amazon Web Services resources after you opt in. For more information, see Metrics analyzed by
    Compute Optimizer in the Compute Optimizer User Guide. Inactive - Opts out your account from the Compute Optimizer
    service. Your account's recommendations and related metrics data will be deleted from Compute Optimizer after you
    opt out. The Pending and Failed options ca"""

    include_member_accounts: Optional[bool] = Field(default=UNSET, alias="includeMemberAccounts")
    """Indicates whether to enroll member accounts of the organization if the account is the management account of an
    organization."""


class UpdateEnrollmentStatusRequestDict(TypedDict):
    status: StatusUpdateEnrollmentStatusRequestOrStr
    include_member_accounts: NotRequired[bool]
