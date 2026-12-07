from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecs_savings_estimation_mode import EcsSavingsEstimationMode, EcsSavingsEstimationModeDict
from .enums.look_back_period_ecs_effective_recommendation_preferences import (
    LookBackPeriodEcsEffectiveRecommendationPreferencesOrStr,
)


class EcsEffectiveRecommendationPreferences(SdkBaseModel):
    savings_estimation_mode: Optional[EcsSavingsEstimationMode] = Field(default=UNSET, alias="savingsEstimationMode")
    look_back_period: Optional[LookBackPeriodEcsEffectiveRecommendationPreferencesOrStr] = Field(
        default=UNSET, alias="lookBackPeriod"
    )
    """The number of days the Amazon ECS service utilization metrics were analyzed."""


class EcsEffectiveRecommendationPreferencesDict(TypedDict):
    savings_estimation_mode: NotRequired[EcsSavingsEstimationModeDict]
    look_back_period: NotRequired[LookBackPeriodEcsEffectiveRecommendationPreferencesOrStr]
