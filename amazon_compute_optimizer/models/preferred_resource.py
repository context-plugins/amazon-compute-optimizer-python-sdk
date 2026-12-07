from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_preferred_resource import NamePreferredResourceOrStr


class PreferredResource(SdkBaseModel):
    name: Optional[NamePreferredResourceOrStr] = UNSET
    """The type of preferred resource to customize. Compute Optimizer only supports the customization of
    Ec2InstanceTypes."""

    include_list: Optional[list[str]] = Field(default=UNSET, alias="includeList")
    """The preferred resource type values to include in the recommendation candidates. You can specify the exact
    resource type value, such as m5.large, or use wild card expressions, such as m5. If this isn’t specified, all
    supported resources are included by default. You can specify up to 1000 values in this list."""

    exclude_list: Optional[list[str]] = Field(default=UNSET, alias="excludeList")
    """The preferred resource type values to exclude from the recommendation candidates. If this isn’t specified, all
    supported resources are included by default. You can specify up to 1000 values in this list."""


class PreferredResourceDict(TypedDict):
    name: NotRequired[NamePreferredResourceOrStr]
    include_list: NotRequired[list[str]]
    exclude_list: NotRequired[list[str]]
