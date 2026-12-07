from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .get_recommendation_error import GetRecommendationError, GetRecommendationErrorDict
from .license_recommendation import LicenseRecommendation, LicenseRecommendationDict


class GetLicenseRecommendationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to advance to the next page of license recommendations."""

    license_recommendations: Optional[list[LicenseRecommendation]] = Field(
        default=UNSET, alias="licenseRecommendations"
    )
    """An array of objects that describe license recommendations."""

    errors: Optional[list[GetRecommendationError]] = UNSET
    """An array of objects that describe errors of the request."""


class GetLicenseRecommendationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    license_recommendations: NotRequired[list[LicenseRecommendationDict]]
    errors: NotRequired[list[GetRecommendationErrorDict]]
