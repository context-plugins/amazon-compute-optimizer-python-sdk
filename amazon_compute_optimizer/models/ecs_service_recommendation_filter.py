from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_ecs_service_recommendation_filter import NameEcsServiceRecommendationFilterOrStr


class EcsServiceRecommendationFilter(SdkBaseModel):
    name: Optional[NameEcsServiceRecommendationFilterOrStr] = UNSET
    """The name of the filter. Specify Finding to return recommendations with a specific finding classification. Specify
    FindingReasonCode to return recommendations with a specific finding reason code. You can filter your Amazon ECS
    service recommendations by tag:key and tag-key tags. A tag:key is a key and value combination of a tag assigned to
    your Amazon ECS service recommendations. Use the tag key in the filter name and the tag value as the filter value.
    For example, to find all Amazon ECS service recommendations that have a tag with the key of Owner and the value of
    TeamA, specify tag:Owner for"""

    values: Optional[list[str]] = UNSET
    """The value of the filter. The valid values for this parameter are as follows: If you specify the name parameter as
    Finding, specify Optimized, Underprovisioned, or Overprovisioned. If you specify the name parameter as
    FindingReasonCode, specify CPUUnderprovisioned, CPUOverprovisioned, MemoryUnderprovisioned, or
    MemoryOverprovisioned."""


class EcsServiceRecommendationFilterDict(TypedDict):
    name: NotRequired[NameEcsServiceRecommendationFilterOrStr]
    values: NotRequired[list[str]]
