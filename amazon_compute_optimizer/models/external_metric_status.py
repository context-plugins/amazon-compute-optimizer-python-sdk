from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_code import StatusCodeOrStr


class ExternalMetricStatus(SdkBaseModel):
    status_code: Optional[StatusCodeOrStr] = Field(default=UNSET, alias="statusCode")
    """The status code for Compute Optimizer's integration with an external metrics provider."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for Compute Optimizer's integration status with your external metric provider."""


class ExternalMetricStatusDict(TypedDict):
    status_code: NotRequired[StatusCodeOrStr]
    status_reason: NotRequired[str]
