from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameRdsdbRecommendationFilter(str, Enum):
    """The name of the filter. Specify Finding to return recommendations with a specific finding classification. You can
    filter your DB instance recommendations by tag:key and tag-key tags. A tag:key is a key and value combination of a
    tag assigned to your DB instance recommendations. Use the tag key in the filter name and the tag value as the filter
    value. For example, to find all DB instance recommendations that have a tag with the key of Owner and the value of
    TeamA, specify tag:Owner for the filter name and TeamA for the filter value. A tag-key is the key of a tag assigned
    to your DB instance rec"""

    INSTANCE_FINDING = "InstanceFinding"
    INSTANCE_FINDING_REASON_CODE = "InstanceFindingReasonCode"
    STORAGE_FINDING = "StorageFinding"
    STORAGE_FINDING_REASON_CODE = "StorageFindingReasonCode"
    IDLE = "Idle"

    __str__ = str.__str__


NameRdsdbRecommendationFilterOrStr: TypeAlias = Annotated[
    NameRdsdbRecommendationFilter | str, open_enum_validator(NameRdsdbRecommendationFilter)
]
