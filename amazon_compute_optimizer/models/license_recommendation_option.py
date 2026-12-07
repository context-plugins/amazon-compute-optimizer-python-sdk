from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.license_edition_license_recommendation_option import LicenseEditionLicenseRecommendationOptionOrStr
from .enums.license_model_license_recommendation_option import LicenseModelLicenseRecommendationOptionOrStr
from .savings_opportunity import SavingsOpportunity, SavingsOpportunityDict


class LicenseRecommendationOption(SdkBaseModel):
    rank: Optional[int] = UNSET
    """The rank of the license recommendation option. The top recommendation option is ranked as 1."""

    operating_system: Optional[str] = Field(default=UNSET, alias="operatingSystem")
    """The operating system of a license recommendation option."""

    license_edition: Optional[LicenseEditionLicenseRecommendationOptionOrStr] = Field(
        default=UNSET, alias="licenseEdition"
    )
    """The recommended edition of the license for the application that runs on the instance."""

    license_model: Optional[LicenseModelLicenseRecommendationOptionOrStr] = Field(default=UNSET, alias="licenseModel")
    """The recommended license type associated with the instance."""

    savings_opportunity: Optional[SavingsOpportunity] = Field(default=UNSET, alias="savingsOpportunity")


class LicenseRecommendationOptionDict(TypedDict):
    rank: NotRequired[int]
    operating_system: NotRequired[str]
    license_edition: NotRequired[LicenseEditionLicenseRecommendationOptionOrStr]
    license_model: NotRequired[LicenseModelLicenseRecommendationOptionOrStr]
    savings_opportunity: NotRequired[SavingsOpportunityDict]
