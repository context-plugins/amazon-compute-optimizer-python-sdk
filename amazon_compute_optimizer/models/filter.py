from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_filter import NameFilterOrStr


class Filter(SdkBaseModel):
    name: Optional[NameFilterOrStr] = UNSET
    """The name of the filter. Specify Finding to return recommendations with a specific finding classification. For
    example, Underprovisioned. Specify RecommendationSourceType to return recommendations of a specific resource type.
    For example, Ec2Instance. Specify FindingReasonCodes to return recommendations with a specific finding reason code.
    For example, CPUUnderprovisioned. Specify InferredWorkloadTypes to return recommendations of a specific inferred
    workload. For example, Redis. You can filter your EC2 instance recommendations by tag:key and tag-key tags. A
    tag:key is a key and value combinati"""

    values: Optional[list[str]] = UNSET
    """The value of the filter. The valid values for this parameter are as follows, depending on what you specify for
    the name parameter and the resource type that you wish to filter results for: Specify Optimized or NotOptimized if
    you specify the name parameter as Finding and you want to filter results for Auto Scaling groups. Specify
    Underprovisioned, Overprovisioned, or Optimized if you specify the name parameter as Finding and you want to filter
    results for EC2 instances. Specify Ec2Instance or AutoScalingGroup if you specify the name parameter as
    RecommendationSourceType. Specify one of the fol"""


class FilterDict(TypedDict):
    name: NotRequired[NameFilterOrStr]
    values: NotRequired[list[str]]
