from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_size_configuration import MemorySizeConfiguration, MemorySizeConfigurationDict


class ContainerRecommendation(SdkBaseModel):
    container_name: Optional[str] = Field(default=UNSET, alias="containerName")
    """The name of the container."""

    memory_size_configuration: Optional[MemorySizeConfiguration] = Field(default=UNSET, alias="memorySizeConfiguration")
    cpu: Optional[int] = UNSET
    """The recommended number of CPU units reserved for the container."""


class ContainerRecommendationDict(TypedDict):
    container_name: NotRequired[str]
    memory_size_configuration: NotRequired[MemorySizeConfigurationDict]
    cpu: NotRequired[int]
