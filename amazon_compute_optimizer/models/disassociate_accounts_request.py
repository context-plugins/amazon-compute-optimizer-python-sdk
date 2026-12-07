from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisassociateAccountsRequest(SdkBaseModel):
    account_ids: list[str] = Field(alias="accountIds")
    """The IDs of the member accounts to disassociate."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique identifier to ensure idempotency of the request."""


class DisassociateAccountsRequestDict(TypedDict):
    account_ids: list[str]
    client_token: NotRequired[str]
