from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameFilter(str, Enum):
    """The name of the filter. Specify Finding to return recommendations with a specific finding classification. For
    example, Underprovisioned. Specify RecommendationSourceType to return recommendations of a specific resource type.
    For example, Ec2Instance. Specify FindingReasonCodes to return recommendations with a specific finding reason code.
    For example, CPUUnderprovisioned. Specify InferredWorkloadTypes to return recommendations of a specific inferred
    workload. For example, Redis. You can filter your EC2 instance recommendations by tag:key and tag-key tags. A
    tag:key is a key and value combinati"""

    FINDING = "Finding"
    FINDING_REASON_CODES = "FindingReasonCodes"
    RECOMMENDATION_SOURCE_TYPE = "RecommendationSourceType"
    INFERRED_WORKLOAD_TYPES = "InferredWorkloadTypes"

    __str__ = str.__str__


NameFilterOrStr: TypeAlias = Annotated[NameFilter | str, open_enum_validator(NameFilter)]
