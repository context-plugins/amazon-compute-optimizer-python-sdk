from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source_aws_compute_optimizer_operations_api import SourceAwsComputeOptimizerOperationsApiOrStr


class RdsSavingsEstimationMode(SdkBaseModel):
    source: Optional[SourceAwsComputeOptimizerOperationsApiOrStr] = UNSET
    """Describes the source for calculating the savings opportunity for DB instances."""


class RdsSavingsEstimationModeDict(TypedDict):
    source: NotRequired[SourceAwsComputeOptimizerOperationsApiOrStr]
