from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_lambda_function_recommendation_filter import NameLambdaFunctionRecommendationFilterOrStr


class LambdaFunctionRecommendationFilter(SdkBaseModel):
    name: Optional[NameLambdaFunctionRecommendationFilterOrStr] = UNSET
    """The name of the filter. Specify Finding to return recommendations with a specific finding classification (for
    example, NotOptimized). Specify FindingReasonCode to return recommendations with a specific finding reason code (for
    example, MemoryUnderprovisioned). You can filter your Lambda function recommendations by tag:key and tag-key tags. A
    tag:key is a key and value combination of a tag assigned to your Lambda function recommendations. Use the tag key in
    the filter name and the tag value as the filter value. For example, to find all Lambda function recommendations that
    have a tag with the ke"""

    values: Optional[list[str]] = UNSET
    """The value of the filter. The valid values for this parameter are as follows, depending on what you specify for
    the name parameter: Specify Optimized, NotOptimized, or Unavailable if you specify the name parameter as Finding.
    Specify MemoryOverprovisioned, MemoryUnderprovisioned, InsufficientData, or Inconclusive if you specify the name
    parameter as FindingReasonCode."""


class LambdaFunctionRecommendationFilterDict(TypedDict):
    name: NotRequired[NameLambdaFunctionRecommendationFilterOrStr]
    values: NotRequired[list[str]]
