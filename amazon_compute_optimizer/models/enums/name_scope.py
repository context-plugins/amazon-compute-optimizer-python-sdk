from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameScope(str, Enum):
    """The name of the scope. The following scopes are possible: Organization - Specifies that the recommendation
    preference applies at the organization level, for all member accounts of an organization. AccountId - Specifies that
    the recommendation preference applies at the account level, for all resources of a given resource type in an
    account. ResourceArn - Specifies that the recommendation preference applies at the individual resource level."""

    ORGANIZATION = "Organization"
    ACCOUNT_ID = "AccountId"
    RESOURCE_ARN = "ResourceArn"

    __str__ = str.__str__


NameScopeOrStr: TypeAlias = Annotated[NameScope | str, open_enum_validator(NameScope)]
