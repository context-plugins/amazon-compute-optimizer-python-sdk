from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Gpu(SdkBaseModel):
    gpu_count: Optional[int] = Field(default=UNSET, alias="gpuCount")
    """The number of GPUs for the instance type."""

    gpu_memory_size_in_mi_b: Optional[int] = Field(default=UNSET, alias="gpuMemorySizeInMiB")
    """The total size of the memory for the GPU accelerators for the instance type, in MiB."""


class GpuDict(TypedDict):
    gpu_count: NotRequired[int]
    gpu_memory_size_in_mi_b: NotRequired[int]
