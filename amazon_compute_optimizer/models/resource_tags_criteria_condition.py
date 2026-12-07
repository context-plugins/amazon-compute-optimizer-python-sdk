from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison import ComparisonOrStr


class ResourceTagsCriteriaCondition(SdkBaseModel):
    comparison: Optional[ComparisonOrStr] = UNSET
    """The comparison operator used to evaluate the attribute against the specified values."""

    key: Optional[str] = UNSET
    """The tag key to use for comparison when filtering resources."""

    values: Optional[list[str]] = UNSET
    """List of tag values to compare against when filtering resources."""


class ResourceTagsCriteriaConditionDict(TypedDict):
    comparison: NotRequired[ComparisonOrStr]
    key: NotRequired[str]
    values: NotRequired[list[str]]
