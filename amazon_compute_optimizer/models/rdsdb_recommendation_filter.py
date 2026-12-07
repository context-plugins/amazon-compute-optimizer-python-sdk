from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_rdsdb_recommendation_filter import NameRdsdbRecommendationFilterOrStr


class RdsdbRecommendationFilter(SdkBaseModel):
    name: Optional[NameRdsdbRecommendationFilterOrStr] = UNSET
    """The name of the filter. Specify Finding to return recommendations with a specific finding classification. You can
    filter your DB instance recommendations by tag:key and tag-key tags. A tag:key is a key and value combination of a
    tag assigned to your DB instance recommendations. Use the tag key in the filter name and the tag value as the filter
    value. For example, to find all DB instance recommendations that have a tag with the key of Owner and the value of
    TeamA, specify tag:Owner for the filter name and TeamA for the filter value. A tag-key is the key of a tag assigned
    to your DB instance rec"""

    values: Optional[list[str]] = UNSET
    """The value of the filter."""


class RdsdbRecommendationFilterDict(TypedDict):
    name: NotRequired[NameRdsdbRecommendationFilterOrStr]
    values: NotRequired[list[str]]
