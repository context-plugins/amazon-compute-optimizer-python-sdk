from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gpu import Gpu, GpuDict


class GpuInfo(SdkBaseModel):
    gpus: Optional[list[Gpu]] = UNSET
    """Describes the GPU accelerators for the instance type."""


class GpuInfoDict(TypedDict):
    gpus: NotRequired[list[GpuDict]]
