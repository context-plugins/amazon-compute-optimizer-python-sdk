from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source_instance_savings_estimation_mode import SourceInstanceSavingsEstimationModeOrStr


class InstanceSavingsEstimationMode(SdkBaseModel):
    source: Optional[SourceInstanceSavingsEstimationModeOrStr] = UNSET
    """Describes the source for calculating the savings opportunity for Amazon EC2 instances."""


class InstanceSavingsEstimationModeDict(TypedDict):
    source: NotRequired[SourceInstanceSavingsEstimationModeOrStr]
