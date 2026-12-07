from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageFindingReasonCode(str, Enum):
    EBS_VOLUME_ALLOCATED_STORAGE_UNDERPROVISIONED = "EBSVolumeAllocatedStorageUnderprovisioned"
    EBS_VOLUME_THROUGHPUT_UNDERPROVISIONED = "EBSVolumeThroughputUnderprovisioned"
    EBS_VOLUME_IOPS_OVERPROVISIONED = "EBSVolumeIOPSOverprovisioned"
    EBS_VOLUME_THROUGHPUT_OVERPROVISIONED = "EBSVolumeThroughputOverprovisioned"
    NEW_GENERATION_STORAGE_TYPE_AVAILABLE = "NewGenerationStorageTypeAvailable"
    DB_CLUSTER_STORAGE_OPTION_AVAILABLE = "DBClusterStorageOptionAvailable"
    DB_CLUSTER_STORAGE_SAVINGS_AVAILABLE = "DBClusterStorageSavingsAvailable"

    __str__ = str.__str__


StorageFindingReasonCodeOrStr: TypeAlias = Annotated[
    StorageFindingReasonCode | str, open_enum_validator(StorageFindingReasonCode)
]
