from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source_lambda_savings_estimation_mode import SourceLambdaSavingsEstimationModeOrStr


class LambdaSavingsEstimationMode(SdkBaseModel):
    source: Optional[SourceLambdaSavingsEstimationModeOrStr] = UNSET
    """Describes the source for calculation of savings opportunity for Lambda functions."""


class LambdaSavingsEstimationModeDict(TypedDict):
    source: NotRequired[SourceLambdaSavingsEstimationModeOrStr]
