from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformDifference(str, Enum):
    HYPERVISOR = "Hypervisor"
    NETWORK_INTERFACE = "NetworkInterface"
    STORAGE_INTERFACE = "StorageInterface"
    INSTANCE_STORE_AVAILABILITY = "InstanceStoreAvailability"
    VIRTUALIZATION_TYPE = "VirtualizationType"
    ARCHITECTURE = "Architecture"

    __str__ = str.__str__


PlatformDifferenceOrStr: TypeAlias = Annotated[PlatformDifference | str, open_enum_validator(PlatformDifference)]
