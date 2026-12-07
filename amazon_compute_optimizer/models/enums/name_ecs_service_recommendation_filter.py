from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameEcsServiceRecommendationFilter(str, Enum):
    """The name of the filter. Specify Finding to return recommendations with a specific finding classification. Specify
    FindingReasonCode to return recommendations with a specific finding reason code. You can filter your Amazon ECS
    service recommendations by tag:key and tag-key tags. A tag:key is a key and value combination of a tag assigned to
    your Amazon ECS service recommendations. Use the tag key in the filter name and the tag value as the filter value.
    For example, to find all Amazon ECS service recommendations that have a tag with the key of Owner and the value of
    TeamA, specify tag:Owner for"""

    FINDING = "Finding"
    FINDING_REASON_CODE = "FindingReasonCode"

    __str__ = str.__str__


NameEcsServiceRecommendationFilterOrStr: TypeAlias = Annotated[
    NameEcsServiceRecommendationFilter | str, open_enum_validator(NameEcsServiceRecommendationFilter)
]
