from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRecommendationError(SdkBaseModel):
    identifier: Optional[str] = UNSET
    """The ID of the error."""

    code: Optional[str] = UNSET
    """The error code."""

    message: Optional[str] = UNSET
    """The message, or reason, for the error."""


class GetRecommendationErrorDict(TypedDict):
    identifier: NotRequired[str]
    code: NotRequired[str]
    message: NotRequired[str]
