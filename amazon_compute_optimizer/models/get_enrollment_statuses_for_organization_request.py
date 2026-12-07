from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enrollment_filter import EnrollmentFilter, EnrollmentFilterDict


class GetEnrollmentStatusesForOrganizationRequest(SdkBaseModel):
    filters: Optional[list[EnrollmentFilter]] = UNSET
    """An array of objects to specify a filter that returns a more specific list of account enrollment statuses."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to advance to the next page of account enrollment statuses."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of account enrollment statuses to return with a single request. You can specify up to 100
    statuses to return with each request. To retrieve the remaining results, make another request with the returned
    nextToken value."""


class GetEnrollmentStatusesForOrganizationRequestDict(TypedDict):
    filters: NotRequired[list[EnrollmentFilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
