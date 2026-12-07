from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameLicenseRecommendationFilter(str, Enum):
    """The name of the filter. Specify Finding to return recommendations with a specific finding classification. Specify
    FindingReasonCode to return recommendations with a specific finding reason code. You can filter your license
    recommendations by tag:key and tag-key tags. A tag:key is a key and value combination of a tag assigned to your
    license recommendations. Use the tag key in the filter name and the tag value as the filter value. For example, to
    find all license recommendations that have a tag with the key of Owner and the value of TeamA, specify tag:Owner for
    the filter name and TeamA for the"""

    FINDING = "Finding"
    FINDING_REASON_CODE = "FindingReasonCode"
    LICENSE_NAME = "LicenseName"

    __str__ = str.__str__


NameLicenseRecommendationFilterOrStr: TypeAlias = Annotated[
    NameLicenseRecommendationFilter | str, open_enum_validator(NameLicenseRecommendationFilter)
]
