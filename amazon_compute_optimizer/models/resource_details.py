from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_volume import EbsVolume, EbsVolumeDict


class ResourceDetails(SdkBaseModel):
    """Exactly one member is set."""

    ebs_volume: Optional[EbsVolume] = Field(default=UNSET, alias="ebsVolume")


class ResourceDetailsDict(TypedDict):
    ebs_volume: NotRequired[EbsVolumeDict]
