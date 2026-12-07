from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameRdsDatabaseProjectedMetric(str, Enum):
    """The name of the projected metric."""

    CPU = "CPU"
    MEMORY = "Memory"
    EBS_VOLUME_STORAGE_SPACE_UTILIZATION = "EBSVolumeStorageSpaceUtilization"
    NETWORK_RECEIVE_THROUGHPUT = "NetworkReceiveThroughput"
    NETWORK_TRANSMIT_THROUGHPUT = "NetworkTransmitThroughput"
    EBS_VOLUME_READ_IOPS = "EBSVolumeReadIOPS"
    EBS_VOLUME_WRITE_IOPS = "EBSVolumeWriteIOPS"
    EBS_VOLUME_READ_THROUGHPUT = "EBSVolumeReadThroughput"
    EBS_VOLUME_WRITE_THROUGHPUT = "EBSVolumeWriteThroughput"
    DATABASE_CONNECTIONS = "DatabaseConnections"
    STORAGE_NETWORK_RECEIVE_THROUGHPUT = "StorageNetworkReceiveThroughput"
    STORAGE_NETWORK_TRANSMIT_THROUGHPUT = "StorageNetworkTransmitThroughput"
    AURORA_MEMORY_HEALTH_STATE = "AuroraMemoryHealthState"
    AURORA_MEMORY_NUM_DECLINED_SQL = "AuroraMemoryNumDeclinedSql"
    AURORA_MEMORY_NUM_KILL_CONN_TOTAL = "AuroraMemoryNumKillConnTotal"
    AURORA_MEMORY_NUM_KILL_QUERY_TOTAL = "AuroraMemoryNumKillQueryTotal"
    READ_IOPS_EPHEMERAL_STORAGE = "ReadIOPSEphemeralStorage"
    WRITE_IOPS_EPHEMERAL_STORAGE = "WriteIOPSEphemeralStorage"
    VOLUME_READ_IOPS = "VolumeReadIOPs"
    VOLUME_BYTES_USED = "VolumeBytesUsed"
    VOLUME_WRITE_IOPS = "VolumeWriteIOPs"

    __str__ = str.__str__


NameRdsDatabaseProjectedMetricOrStr: TypeAlias = Annotated[
    NameRdsDatabaseProjectedMetric | str, open_enum_validator(NameRdsDatabaseProjectedMetric)
]
