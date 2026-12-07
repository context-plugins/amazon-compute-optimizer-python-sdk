from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameIdleUtilizationMetric(str, Enum):
    """The name of the utilization metric."""

    CPU = "CPU"
    MEMORY = "Memory"
    NETWORK_OUT_BYTES_PER_SECOND = "NetworkOutBytesPerSecond"
    NETWORK_IN_BYTES_PER_SECOND = "NetworkInBytesPerSecond"
    DATABASE_CONNECTIONS = "DatabaseConnections"
    EBS_VOLUME_READ_IOPS = "EBSVolumeReadIOPS"
    EBS_VOLUME_WRITE_IOPS = "EBSVolumeWriteIOPS"
    VOLUME_READ_OPS_PER_SECOND = "VolumeReadOpsPerSecond"
    VOLUME_WRITE_OPS_PER_SECOND = "VolumeWriteOpsPerSecond"
    ACTIVE_CONNECTION_COUNT = "ActiveConnectionCount"
    PACKETS_IN_FROM_SOURCE = "PacketsInFromSource"
    PACKETS_IN_FROM_DESTINATION = "PacketsInFromDestination"
    CONSUMED_READ_CAPACITY_UNITS = "ConsumedReadCapacityUnits"
    CONSUMED_WRITE_CAPACITY_UNITS = "ConsumedWriteCapacityUnits"
    CONSUMED_CHANGE_DATA_CAPTURE_UNITS = "ConsumedChangeDataCaptureUnits"
    NEW_CONNECTIONS = "NewConnections"
    ENGINE_CPU_UTILIZATION = "EngineCPUUtilization"
    CACHE_HITS = "CacheHits"
    CACHE_MISSES = "CacheMisses"
    KEYSPACE_HITS = "KeyspaceHits"
    KEYSPACE_MISSES = "KeyspaceMisses"
    IS_IDLE = "IsIdle"
    USER_CONNECTED = "UserConnected"
    INVOCATIONS = "Invocations"
    GET_TYPE_CMDS = "GetTypeCmds"
    SET_TYPE_CMDS = "SetTypeCmds"
    ELASTI_CACHE_PROCESSING_UNITS = "ElastiCacheProcessingUnits"
    CURR_CONNECTIONS = "CurrConnections"

    __str__ = str.__str__


NameIdleUtilizationMetricOrStr: TypeAlias = Annotated[
    NameIdleUtilizationMetric | str, open_enum_validator(NameIdleUtilizationMetric)
]
