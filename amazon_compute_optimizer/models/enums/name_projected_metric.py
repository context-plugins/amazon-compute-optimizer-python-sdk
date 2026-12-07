from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameProjectedMetric(str, Enum):
    """The name of the projected utilization metric. The following projected utilization metrics are returned: Cpu - The
    projected percentage of allocated EC2 compute units that would be in use on the recommendation option had you used
    that resource during the analyzed period. This metric identifies the processing power required to run an application
    on the recommendation option. Depending on the instance type, tools in your operating system can show a lower
    percentage than CloudWatch when the instance is not allocated a full processor core. Memory - The percentage of
    memory that would be in use on t"""

    CPU = "Cpu"
    MEMORY = "Memory"
    EBS_READ_OPS_PER_SECOND = "EBS_READ_OPS_PER_SECOND"
    EBS_WRITE_OPS_PER_SECOND = "EBS_WRITE_OPS_PER_SECOND"
    EBS_READ_BYTES_PER_SECOND = "EBS_READ_BYTES_PER_SECOND"
    EBS_WRITE_BYTES_PER_SECOND = "EBS_WRITE_BYTES_PER_SECOND"
    DISK_READ_OPS_PER_SECOND = "DISK_READ_OPS_PER_SECOND"
    DISK_WRITE_OPS_PER_SECOND = "DISK_WRITE_OPS_PER_SECOND"
    DISK_READ_BYTES_PER_SECOND = "DISK_READ_BYTES_PER_SECOND"
    DISK_WRITE_BYTES_PER_SECOND = "DISK_WRITE_BYTES_PER_SECOND"
    NETWORK_IN_BYTES_PER_SECOND = "NETWORK_IN_BYTES_PER_SECOND"
    NETWORK_OUT_BYTES_PER_SECOND = "NETWORK_OUT_BYTES_PER_SECOND"
    NETWORK_PACKETS_IN_PER_SECOND = "NETWORK_PACKETS_IN_PER_SECOND"
    NETWORK_PACKETS_OUT_PER_SECOND = "NETWORK_PACKETS_OUT_PER_SECOND"
    GPU_PERCENTAGE = "GPU_PERCENTAGE"
    GPU_MEMORY_PERCENTAGE = "GPU_MEMORY_PERCENTAGE"

    __str__ = str.__str__


NameProjectedMetricOrStr: TypeAlias = Annotated[NameProjectedMetric | str, open_enum_validator(NameProjectedMetric)]
