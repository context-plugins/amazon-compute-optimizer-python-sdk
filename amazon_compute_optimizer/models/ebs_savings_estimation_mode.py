from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source_ebs_savings_estimation_mode import SourceEbsSavingsEstimationModeOrStr


class EbsSavingsEstimationMode(SdkBaseModel):
    source: Optional[SourceEbsSavingsEstimationModeOrStr] = UNSET
    """Describes the source for calculating the savings opportunity for Amazon EBS volumes."""


class EbsSavingsEstimationModeDict(TypedDict):
    source: NotRequired[SourceEbsSavingsEstimationModeOrStr]
