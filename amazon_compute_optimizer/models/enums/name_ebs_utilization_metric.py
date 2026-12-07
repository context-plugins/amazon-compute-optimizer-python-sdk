from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameEbsUtilizationMetric(str, Enum):
    """The name of the utilization metric. The following utilization metrics are available: VolumeReadOpsPerSecond - The
    completed read operations per second from the volume in a specified period of time. Unit: Count
    VolumeWriteOpsPerSecond - The completed write operations per second to the volume in a specified period of time.
    Unit: Count VolumeReadBytesPerSecond - The bytes read per second from the volume in a specified period of time.
    Unit: Bytes VolumeWriteBytesPerSecond - The bytes written to the volume in a specified period of time. Unit: Bytes
    VolumeIOPSExceeded - Indicates whether the volume'"""

    VOLUME_READ_OPS_PER_SECOND = "VolumeReadOpsPerSecond"
    VOLUME_WRITE_OPS_PER_SECOND = "VolumeWriteOpsPerSecond"
    VOLUME_READ_BYTES_PER_SECOND = "VolumeReadBytesPerSecond"
    VOLUME_WRITE_BYTES_PER_SECOND = "VolumeWriteBytesPerSecond"
    VOLUME_IOPS_EXCEEDED = "VolumeIOPSExceeded"
    VOLUME_THROUGHPUT_EXCEEDED = "VolumeThroughputExceeded"

    __str__ = str.__str__


NameEbsUtilizationMetricOrStr: TypeAlias = Annotated[
    NameEbsUtilizationMetric | str, open_enum_validator(NameEbsUtilizationMetric)
]
