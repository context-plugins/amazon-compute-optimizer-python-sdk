from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_effective_preferred_resource import NameEffectivePreferredResourceOrStr


class EffectivePreferredResource(SdkBaseModel):
    name: Optional[NameEffectivePreferredResourceOrStr] = UNSET
    """The name of the preferred resource list."""

    include_list: Optional[list[str]] = Field(default=UNSET, alias="includeList")
    """The list of preferred resource values that you want considered as rightsizing recommendation candidates."""

    effective_include_list: Optional[list[str]] = Field(default=UNSET, alias="effectiveIncludeList")
    """The expanded version of your preferred resource's include list."""

    exclude_list: Optional[list[str]] = Field(default=UNSET, alias="excludeList")
    """The list of preferred resources values that you want excluded from rightsizing recommendation candidates."""


class EffectivePreferredResourceDict(TypedDict):
    name: NotRequired[NameEffectivePreferredResourceOrStr]
    include_list: NotRequired[list[str]]
    effective_include_list: NotRequired[list[str]]
    exclude_list: NotRequired[list[str]]
