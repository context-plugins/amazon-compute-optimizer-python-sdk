from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_scope import NameScopeOrStr


class Scope(SdkBaseModel):
    name: Optional[NameScopeOrStr] = UNSET
    """The name of the scope. The following scopes are possible: Organization - Specifies that the recommendation
    preference applies at the organization level, for all member accounts of an organization. AccountId - Specifies that
    the recommendation preference applies at the account level, for all resources of a given resource type in an
    account. ResourceArn - Specifies that the recommendation preference applies at the individual resource level."""

    value: Optional[str] = UNSET
    """The value of the scope. If you specified the name of the scope as: Organization - The value must be ALL_ACCOUNTS.
    AccountId - The value must be a 12-digit Amazon Web Services account ID. ResourceArn - The value must be the Amazon
    Resource Name (ARN) of an EC2 instance or an Auto Scaling group. Only EC2 instance and Auto Scaling group ARNs are
    currently supported."""


class ScopeDict(TypedDict):
    name: NotRequired[NameScopeOrStr]
    value: NotRequired[str]
