from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.organization_rule_mode import OrganizationRuleModeOrStr
from .enums.status import StatusOrStr


class AccountInfo(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The ID of the Amazon Web Services account."""

    status: StatusOrStr
    """The enrollment status of the account: Active, Inactive, Pending, or Failed."""

    organization_rule_mode: OrganizationRuleModeOrStr = Field(alias="organizationRuleMode")
    """Specifies whether the management account can create Automation rules that implement optimization actions for this
    account."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the current Automation enrollment status."""

    last_updated_timestamp: str = Field(alias="lastUpdatedTimestamp")
    """The timestamp when the account's Automation enrollment status was last updated."""


class AccountInfoDict(TypedDict):
    account_id: str
    status: StatusOrStr
    organization_rule_mode: OrganizationRuleModeOrStr
    status_reason: NotRequired[str]
    last_updated_timestamp: str
