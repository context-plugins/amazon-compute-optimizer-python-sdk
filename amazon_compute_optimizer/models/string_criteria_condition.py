from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison import ComparisonOrStr


class StringCriteriaCondition(SdkBaseModel):
    comparison: Optional[ComparisonOrStr] = UNSET
    """The comparison operator used to evaluate the attribute against the specified values."""

    values: Optional[list[str]] = UNSET
    """List of string values to compare against when applying the criteria condition."""


class StringCriteriaConditionDict(TypedDict):
    comparison: NotRequired[ComparisonOrStr]
    values: NotRequired[list[str]]
