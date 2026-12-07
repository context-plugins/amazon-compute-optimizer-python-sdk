from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source_ecs_savings_estimation_mode import SourceEcsSavingsEstimationModeOrStr


class EcsSavingsEstimationMode(SdkBaseModel):
    source: Optional[SourceEcsSavingsEstimationModeOrStr] = UNSET
    """Describes the source for calculating the savings opportunity for Amazon ECS services."""


class EcsSavingsEstimationModeDict(TypedDict):
    source: NotRequired[SourceEcsSavingsEstimationModeOrStr]
