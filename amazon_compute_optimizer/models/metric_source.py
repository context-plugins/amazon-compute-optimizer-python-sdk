from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.provider import ProviderOrStr


class MetricSource(SdkBaseModel):
    provider: Optional[ProviderOrStr] = UNSET
    """The name of the metric source provider."""

    provider_arn: Optional[str] = Field(default=UNSET, alias="providerArn")
    """The ARN of the metric source provider."""


class MetricSourceDict(TypedDict):
    provider: NotRequired[ProviderOrStr]
    provider_arn: NotRequired[str]
