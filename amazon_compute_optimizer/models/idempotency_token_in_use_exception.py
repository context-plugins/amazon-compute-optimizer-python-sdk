from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdempotencyTokenInUseException(SdkBaseModel):
    message: Optional[str] = UNSET


class IdempotencyTokenInUseExceptionDict(TypedDict):
    message: NotRequired[str]
