from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AcoAutomationThrottlingException(SdkBaseModel):
    message: Optional[str] = UNSET


class AcoAutomationThrottlingExceptionDict(TypedDict):
    message: NotRequired[str]
