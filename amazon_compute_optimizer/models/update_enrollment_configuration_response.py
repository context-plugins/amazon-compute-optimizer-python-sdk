from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_update_enrollment_configuration_response import StatusUpdateEnrollmentConfigurationResponseOrStr


class UpdateEnrollmentConfigurationResponse(SdkBaseModel):
    status: StatusUpdateEnrollmentConfigurationResponseOrStr
    """The updated enrollment status."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the updated enrollment status."""

    last_updated_timestamp: str = Field(alias="lastUpdatedTimestamp")
    """The timestamp when the enrollment configuration was last updated."""


class UpdateEnrollmentConfigurationResponseDict(TypedDict):
    status: StatusUpdateEnrollmentConfigurationResponseOrStr
    status_reason: NotRequired[str]
    last_updated_timestamp: str
