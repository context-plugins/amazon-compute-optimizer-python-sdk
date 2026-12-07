from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VolumeConfiguration(SdkBaseModel):
    volume_type: Optional[str] = Field(default=UNSET, alias="volumeType")
    """The volume type. The volume types can be the following: General Purpose SSD gp2 and gp3 Provisioned IOPS SSD io1,
    io2, and io2 Block Express Throughput Optimized HDD st1 Cold HDD sc1 Magnetic volumes standard"""

    volume_size: Optional[int] = Field(default=UNSET, alias="volumeSize")
    """The size of the volume, in GiB."""

    volume_baseline_iops: Optional[int] = Field(default=UNSET, alias="volumeBaselineIOPS")
    """The baseline IOPS of the volume."""

    volume_burst_iops: Optional[int] = Field(default=UNSET, alias="volumeBurstIOPS")
    """The burst IOPS of the volume."""

    volume_baseline_throughput: Optional[int] = Field(default=UNSET, alias="volumeBaselineThroughput")
    """The baseline throughput of the volume."""

    volume_burst_throughput: Optional[int] = Field(default=UNSET, alias="volumeBurstThroughput")
    """The burst throughput of the volume."""

    root_volume: Optional[bool] = Field(default=UNSET, alias="rootVolume")
    """Contains the image used to boot the instance during launch."""


class VolumeConfigurationDict(TypedDict):
    volume_type: NotRequired[str]
    volume_size: NotRequired[int]
    volume_baseline_iops: NotRequired[int]
    volume_burst_iops: NotRequired[int]
    volume_baseline_throughput: NotRequired[int]
    volume_burst_throughput: NotRequired[int]
    root_volume: NotRequired[bool]
