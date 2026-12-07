from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_recommendation_filter import LicenseRecommendationFilter, LicenseRecommendationFilterDict


class GetLicenseRecommendationsRequest(SdkBaseModel):
    resource_arns: Optional[list[str]] = Field(default=UNSET, alias="resourceArns")
    """The ARN that identifies the Amazon EC2 instance. The following is the format of the ARN:
    arn:aws:ec2:region:aws_account_id:instance/instance-id"""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to advance to the next page of license recommendations."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of license recommendations to return with a single request. To retrieve the remaining results,
    make another request with the returned nextToken value."""

    filters: Optional[list[LicenseRecommendationFilter]] = UNSET
    """An array of objects to specify a filter that returns a more specific list of license recommendations."""

    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """The ID of the Amazon Web Services account for which to return license recommendations. If your account is the
    management account of an organization, use this parameter to specify the member account for which you want to return
    license recommendations. Only one account ID can be specified per request."""


class GetLicenseRecommendationsRequestDict(TypedDict):
    resource_arns: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[LicenseRecommendationFilterDict]]
    account_ids: NotRequired[list[str]]
