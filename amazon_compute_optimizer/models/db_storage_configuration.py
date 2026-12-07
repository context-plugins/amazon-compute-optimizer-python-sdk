from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbStorageConfiguration(SdkBaseModel):
    storage_type: Optional[str] = Field(default=UNSET, alias="storageType")
    """The type of DB storage."""

    allocated_storage: Optional[int] = Field(default=UNSET, alias="allocatedStorage")
    """The size of the DB storage in gigabytes (GB)."""

    iops: Optional[int] = UNSET
    """The provisioned IOPs of the DB storage."""

    max_allocated_storage: Optional[int] = Field(default=UNSET, alias="maxAllocatedStorage")
    """The maximum limit in gibibytes (GiB) to which Amazon RDS can automatically scale the storage of the DB
    instance."""

    storage_throughput: Optional[int] = Field(default=UNSET, alias="storageThroughput")
    """The storage throughput of the DB storage."""


class DbStorageConfigurationDict(TypedDict):
    storage_type: NotRequired[str]
    allocated_storage: NotRequired[int]
    iops: NotRequired[int]
    max_allocated_storage: NotRequired[int]
    storage_throughput: NotRequired[int]
