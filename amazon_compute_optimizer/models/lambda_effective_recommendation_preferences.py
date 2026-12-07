from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lambda_savings_estimation_mode import LambdaSavingsEstimationMode, LambdaSavingsEstimationModeDict


class LambdaEffectiveRecommendationPreferences(SdkBaseModel):
    savings_estimation_mode: Optional[LambdaSavingsEstimationMode] = Field(default=UNSET, alias="savingsEstimationMode")


class LambdaEffectiveRecommendationPreferencesDict(TypedDict):
    savings_estimation_mode: NotRequired[LambdaSavingsEstimationModeDict]
