from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateAccountsResponse(SdkBaseModel):
    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """The IDs of the member accounts that were successfully associated."""

    errors: Optional[list[str]] = UNSET
    """Any errors that occurred during the association process."""


class AssociateAccountsResponseDict(TypedDict):
    account_ids: NotRequired[list[str]]
    errors: NotRequired[list[str]]
