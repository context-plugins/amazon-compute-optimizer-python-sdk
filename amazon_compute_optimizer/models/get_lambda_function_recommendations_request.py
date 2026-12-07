from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lambda_function_recommendation_filter import (
    LambdaFunctionRecommendationFilter,
    LambdaFunctionRecommendationFilterDict,
)


class GetLambdaFunctionRecommendationsRequest(SdkBaseModel):
    function_arns: Optional[list[str]] = Field(default=UNSET, alias="functionArns")
    """The Amazon Resource Name (ARN) of the functions for which to return recommendations. You can specify a qualified
    or unqualified ARN. If you specify an unqualified ARN without a function version suffix, Compute Optimizer will
    return recommendations for the latest ($LATEST) version of the function. If you specify a qualified ARN with a
    version suffix, Compute Optimizer will return recommendations for the specified function version. For more
    information about using function versions, see Using versions in the Lambda Developer Guide."""

    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """The ID of the Amazon Web Services account for which to return function recommendations. If your account is the
    management account of an organization, use this parameter to specify the member account for which you want to return
    function recommendations. Only one account ID can be specified per request."""

    filters: Optional[list[LambdaFunctionRecommendationFilter]] = UNSET
    """An array of objects to specify a filter that returns a more specific list of function recommendations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to advance to the next page of function recommendations."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of function recommendations to return with a single request. To retrieve the remaining
    results, make another request with the returned nextToken value."""


class GetLambdaFunctionRecommendationsRequestDict(TypedDict):
    function_arns: NotRequired[list[str]]
    account_ids: NotRequired[list[str]]
    filters: NotRequired[list[LambdaFunctionRecommendationFilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
