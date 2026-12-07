from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_ebs_filter import NameEbsFilterOrStr


class EbsFilter(SdkBaseModel):
    name: Optional[NameEbsFilterOrStr] = UNSET
    """The name of the filter. Specify Finding to return recommendations with a specific finding classification (for
    example, NotOptimized). You can filter your Amazon EBS volume recommendations by tag:key and tag-key tags. A tag:key
    is a key and value combination of a tag assigned to your Amazon EBS volume recommendations. Use the tag key in the
    filter name and the tag value as the filter value. For example, to find all Amazon EBS volume recommendations that
    have a tag with the key of Owner and the value of TeamA, specify tag:Owner for the filter name and TeamA for the
    filter value. A tag-key is the"""

    values: Optional[list[str]] = UNSET
    """The value of the filter. The valid values are Optimized, or NotOptimized."""


class EbsFilterDict(TypedDict):
    name: NotRequired[NameEbsFilterOrStr]
    values: NotRequired[list[str]]
