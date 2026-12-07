from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameLambdaFunctionRecommendationFilter(str, Enum):
    """The name of the filter. Specify Finding to return recommendations with a specific finding classification (for
    example, NotOptimized). Specify FindingReasonCode to return recommendations with a specific finding reason code (for
    example, MemoryUnderprovisioned). You can filter your Lambda function recommendations by tag:key and tag-key tags. A
    tag:key is a key and value combination of a tag assigned to your Lambda function recommendations. Use the tag key in
    the filter name and the tag value as the filter value. For example, to find all Lambda function recommendations that
    have a tag with the ke"""

    FINDING = "Finding"
    FINDING_REASON_CODE = "FindingReasonCode"

    __str__ = str.__str__


NameLambdaFunctionRecommendationFilterOrStr: TypeAlias = Annotated[
    NameLambdaFunctionRecommendationFilter | str, open_enum_validator(NameLambdaFunctionRecommendationFilter)
]
