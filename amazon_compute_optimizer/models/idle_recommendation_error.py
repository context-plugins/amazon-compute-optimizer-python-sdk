from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_idle_recommendation_error import ResourceTypeIdleRecommendationErrorOrStr


class IdleRecommendationError(SdkBaseModel):
    identifier: Optional[str] = UNSET
    """The ID of the error."""

    code: Optional[str] = UNSET
    """The error code."""

    message: Optional[str] = UNSET
    """The error message."""

    resource_type: Optional[ResourceTypeIdleRecommendationErrorOrStr] = Field(default=UNSET, alias="resourceType")
    """The type of resource associated with the error."""


class IdleRecommendationErrorDict(TypedDict):
    identifier: NotRequired[str]
    code: NotRequired[str]
    message: NotRequired[str]
    resource_type: NotRequired[ResourceTypeIdleRecommendationErrorOrStr]
