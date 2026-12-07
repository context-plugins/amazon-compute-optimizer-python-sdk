from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison import ComparisonOrStr


class IntegerCriteriaCondition(SdkBaseModel):
    comparison: Optional[ComparisonOrStr] = UNSET
    """The comparison operator used to evaluate the attribute against the specified values."""

    values: Optional[list[int]] = UNSET
    """The list of integer values to compare against using the specified comparison operator."""


class IntegerCriteriaConditionDict(TypedDict):
    comparison: NotRequired[ComparisonOrStr]
    values: NotRequired[list[int]]
