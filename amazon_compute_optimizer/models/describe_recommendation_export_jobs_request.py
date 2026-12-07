from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_filter import JobFilter, JobFilterDict


class DescribeRecommendationExportJobsRequest(SdkBaseModel):
    job_ids: Optional[list[str]] = Field(default=UNSET, alias="jobIds")
    """The identification numbers of the export jobs to return. An export job ID is returned when you create an export
    using the ExportAutoScalingGroupRecommendations or ExportEC2InstanceRecommendations actions. All export jobs created
    in the last seven days are returned if this parameter is omitted."""

    filters: Optional[list[JobFilter]] = UNSET
    """An array of objects to specify a filter that returns a more specific list of export jobs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to advance to the next page of export jobs."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of export jobs to return with a single request. To retrieve the remaining results, make
    another request with the returned nextToken value."""


class DescribeRecommendationExportJobsRequestDict(TypedDict):
    job_ids: NotRequired[list[str]]
    filters: NotRequired[list[JobFilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
