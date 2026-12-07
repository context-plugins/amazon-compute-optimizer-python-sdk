from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceFindingReasonCode(str, Enum):
    CPU_OVERPROVISIONED = "CPUOverprovisioned"
    NETWORK_BANDWIDTH_OVERPROVISIONED = "NetworkBandwidthOverprovisioned"
    EBSIOPS_OVERPROVISIONED = "EBSIOPSOverprovisioned"
    EBSIOPS_UNDERPROVISIONED = "EBSIOPSUnderprovisioned"
    EBS_THROUGHPUT_OVERPROVISIONED = "EBSThroughputOverprovisioned"
    CPU_UNDERPROVISIONED = "CPUUnderprovisioned"
    NETWORK_BANDWIDTH_UNDERPROVISIONED = "NetworkBandwidthUnderprovisioned"
    EBS_THROUGHPUT_UNDERPROVISIONED = "EBSThroughputUnderprovisioned"
    NEW_GENERATION_DB_INSTANCE_CLASS_AVAILABLE = "NewGenerationDBInstanceClassAvailable"
    NEW_ENGINE_VERSION_AVAILABLE = "NewEngineVersionAvailable"
    DB_CLUSTER_WRITER_UNDERPROVISIONED = "DBClusterWriterUnderprovisioned"
    MEMORY_UNDERPROVISIONED = "MemoryUnderprovisioned"
    INSTANCE_STORAGE_READ_IOPS_UNDERPROVISIONED = "InstanceStorageReadIOPSUnderprovisioned"
    INSTANCE_STORAGE_WRITE_IOPS_UNDERPROVISIONED = "InstanceStorageWriteIOPSUnderprovisioned"

    __str__ = str.__str__


InstanceFindingReasonCodeOrStr: TypeAlias = Annotated[
    InstanceFindingReasonCode | str, open_enum_validator(InstanceFindingReasonCode)
]
