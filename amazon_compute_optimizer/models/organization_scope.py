from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OrganizationScope(SdkBaseModel):
    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """List of Amazon Web Services account IDs to include in the organization scope."""


class OrganizationScopeDict(TypedDict):
    account_ids: NotRequired[list[str]]
