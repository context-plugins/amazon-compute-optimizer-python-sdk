from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdempotencyTokenInUseExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class IdempotencyTokenInUseExceptionErrorDict(TypedDict):
    message: NotRequired[str]
