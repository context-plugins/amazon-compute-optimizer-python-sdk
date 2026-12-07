from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Name(str, Enum):
    """The name of the utilization metric. The following utilization metrics are available: Cpu - The percentage of
    allocated EC2 compute units that are currently in use on the instance. This metric identifies the processing power
    required to run an application on the instance. Depending on the instance type, tools in your operating system can
    show a lower percentage than CloudWatch when the instance is not allocated a full processor core. Units: Percent
    Memory - The percentage of memory that is currently in use on the instance. This metric identifies the amount of
    memory required to run an applicati"""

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


NameOrStr: TypeAlias = Annotated[Name | str, open_enum_validator(Name)]
