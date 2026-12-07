from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_compute_optimizer_aws_compute_optimizer_api import (
    StatusAwsComputeOptimizerAwsComputeOptimizerApiOrStr,
)


class AccountEnrollmentStatus(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID."""

    status: Optional[StatusAwsComputeOptimizerAwsComputeOptimizerApiOrStr] = UNSET
    """The account enrollment status."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the account enrollment status. For example, an account might show a status of Pending because
    member accounts of an organization require more time to be enrolled in the service."""

    last_updated_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedTimestamp")
    """The Unix epoch timestamp, in seconds, of when the account enrollment status was last updated."""


class AccountEnrollmentStatusDict(TypedDict):
    account_id: NotRequired[str]
    status: NotRequired[StatusAwsComputeOptimizerAwsComputeOptimizerApiOrStr]
    status_reason: NotRequired[str]
    last_updated_timestamp: NotRequired[RFC3339DateTime]
