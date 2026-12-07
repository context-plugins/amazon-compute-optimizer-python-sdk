from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_info import AccountInfo, AccountInfoDict


class ListAccountsResponse(SdkBaseModel):
    accounts: list[AccountInfo]
    """The list of accounts in your organization enrolled in Compute Optimizer"""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results."""


class ListAccountsResponseDict(TypedDict):
    accounts: list[AccountInfoDict]
    next_token: NotRequired[str]
