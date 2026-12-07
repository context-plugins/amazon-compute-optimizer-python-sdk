from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_savings_estimation_mode import EbsSavingsEstimationMode, EbsSavingsEstimationModeDict
from .enums.look_back_period_ebs_effective_recommendation_preferences import (
    LookBackPeriodEbsEffectiveRecommendationPreferencesOrStr,
)


class EbsEffectiveRecommendationPreferences(SdkBaseModel):
    savings_estimation_mode: Optional[EbsSavingsEstimationMode] = Field(default=UNSET, alias="savingsEstimationMode")
    look_back_period: Optional[LookBackPeriodEbsEffectiveRecommendationPreferencesOrStr] = Field(
        default=UNSET, alias="lookBackPeriod"
    )
    """The number of days for which utilization metrics were analyzed for the volume."""


class EbsEffectiveRecommendationPreferencesDict(TypedDict):
    savings_estimation_mode: NotRequired[EbsSavingsEstimationModeDict]
    look_back_period: NotRequired[LookBackPeriodEbsEffectiveRecommendationPreferencesOrStr]
