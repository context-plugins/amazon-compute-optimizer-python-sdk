from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EbsVolumeConfiguration(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The EBS volume type, such as gp2, gp3, io1, io2, st1, or sc1."""

    size_in_gib: Optional[int] = Field(default=UNSET, alias="sizeInGib")
    """The size of the EBS volume in gibibytes (GiB)."""

    iops: Optional[int] = UNSET
    """The number of I/O operations per second (IOPS) provisioned for the volume."""

    throughput: Optional[int] = UNSET
    """The throughput in MiB/s provisioned for the volume (applicable to gp3, io1, and io2bx volumes)."""


class EbsVolumeConfigurationDict(TypedDict):
    type_: NotRequired[str]
    size_in_gib: NotRequired[int]
    iops: NotRequired[int]
    throughput: NotRequired[int]
