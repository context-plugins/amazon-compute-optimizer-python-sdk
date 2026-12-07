from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_volume_configuration import EbsVolumeConfiguration, EbsVolumeConfigurationDict


class EbsVolume(SdkBaseModel):
    configuration: Optional[EbsVolumeConfiguration] = UNSET


class EbsVolumeDict(TypedDict):
    configuration: NotRequired[EbsVolumeConfigurationDict]
