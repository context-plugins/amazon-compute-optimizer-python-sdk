from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison import ComparisonOrStr


class DoubleCriteriaCondition(SdkBaseModel):
    comparison: Optional[ComparisonOrStr] = UNSET
    """The comparison operator used to evaluate the attribute against the specified values."""

    values: Optional[list[float]] = UNSET
    """The list of double values to compare against using the specified comparison operator."""


class DoubleCriteriaConditionDict(TypedDict):
    comparison: NotRequired[ComparisonOrStr]
    values: NotRequired[list[float]]
