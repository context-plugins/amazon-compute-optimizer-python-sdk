from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_ebs_utilization_metric import NameEbsUtilizationMetricOrStr
from .enums.statistic import StatisticOrStr


class EbsUtilizationMetric(SdkBaseModel):
    name: Optional[NameEbsUtilizationMetricOrStr] = UNSET
    """The name of the utilization metric. The following utilization metrics are available: VolumeReadOpsPerSecond - The
    completed read operations per second from the volume in a specified period of time. Unit: Count
    VolumeWriteOpsPerSecond - The completed write operations per second to the volume in a specified period of time.
    Unit: Count VolumeReadBytesPerSecond - The bytes read per second from the volume in a specified period of time.
    Unit: Bytes VolumeWriteBytesPerSecond - The bytes written to the volume in a specified period of time. Unit: Bytes
    VolumeIOPSExceeded - Indicates whether the volume'"""

    statistic: Optional[StatisticOrStr] = UNSET
    """The statistic of the utilization metric. The Compute Optimizer API, Command Line Interface (CLI), and SDKs return
    utilization metrics using only the Maximum statistic, which is the highest value observed during the specified
    period. The Compute Optimizer console displays graphs for some utilization metrics using the Average statistic,
    which is the value of Sum / SampleCount during the specified period. For more information, see Viewing resource
    recommendations in the Compute Optimizer User Guide. You can also get averaged utilization metric data for your
    resources using Amazon CloudWatch. For"""

    value: Optional[float] = UNSET
    """The value of the utilization metric."""


class EbsUtilizationMetricDict(TypedDict):
    name: NotRequired[NameEbsUtilizationMetricOrStr]
    statistic: NotRequired[StatisticOrStr]
    value: NotRequired[float]
