from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_filter import EbsFilter, EbsFilterDict


class GetEbsVolumeRecommendationsRequest(SdkBaseModel):
    volume_arns: Optional[list[str]] = Field(default=UNSET, alias="volumeArns")
    """The Amazon Resource Name (ARN) of the volumes for which to return recommendations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to advance to the next page of volume recommendations."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of volume recommendations to return with a single request. To retrieve the remaining results,
    make another request with the returned nextToken value."""

    filters: Optional[list[EbsFilter]] = UNSET
    """An array of objects to specify a filter that returns a more specific list of volume recommendations."""

    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """The ID of the Amazon Web Services account for which to return volume recommendations. If your account is the
    management account of an organization, use this parameter to specify the member account for which you want to return
    volume recommendations. Only one account ID can be specified per request."""


class GetEbsVolumeRecommendationsRequestDict(TypedDict):
    volume_arns: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[EbsFilterDict]]
    account_ids: NotRequired[list[str]]
