from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.headroom import HeadroomOrStr
from .enums.threshold import ThresholdOrStr


class CustomizableMetricParameters(SdkBaseModel):
    threshold: Optional[ThresholdOrStr] = UNSET
    """The threshold value used for the specified metric parameter. You can only specify the threshold value for CPU
    utilization."""

    headroom: Optional[HeadroomOrStr] = UNSET
    """The headroom value in percentage used for the specified metric parameter. The following lists the valid values
    for CPU and memory utilization. CPU utilization: PERCENT_30 | PERCENT_20 | PERCENT_0 Memory utilization: PERCENT_30
    | PERCENT_20 | PERCENT_10"""


class CustomizableMetricParametersDict(TypedDict):
    threshold: NotRequired[ThresholdOrStr]
    headroom: NotRequired[HeadroomOrStr]
