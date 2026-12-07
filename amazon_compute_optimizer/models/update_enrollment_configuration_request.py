from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_update_enrollment_configuration_request import StatusUpdateEnrollmentConfigurationRequestOrStr


class UpdateEnrollmentConfigurationRequest(SdkBaseModel):
    status: StatusUpdateEnrollmentConfigurationRequestOrStr
    """The desired enrollment status. Active - Enables the Automation feature for your account. Inactive - Disables the
    Automation feature for your account and stops all of your automation rules. If you opt in again later, all rules
    will be inactive, and you must enable the rules you want to run. You must wait at least 24 hours after opting out to
    opt in again. The Pending and Failed options cannot be used to update the enrollment status of an account. They are
    returned in the response of a request to update the enrollment status of an account. If you are a member account,
    your account must be disass"""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64
    characters long and contain only alphanumeric characters, underscores, and hyphens."""


class UpdateEnrollmentConfigurationRequestDict(TypedDict):
    status: StatusUpdateEnrollmentConfigurationRequestOrStr
    client_token: NotRequired[str]
