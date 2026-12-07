from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommendation_export_job import RecommendationExportJob, RecommendationExportJobDict


class DescribeRecommendationExportJobsResponse(SdkBaseModel):
    recommendation_export_jobs: Optional[list[RecommendationExportJob]] = Field(
        default=UNSET, alias="recommendationExportJobs"
    )
    """An array of objects that describe recommendation export jobs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to advance to the next page of export jobs. This value is null when there are no more pages of
    export jobs to return."""


class DescribeRecommendationExportJobsResponseDict(TypedDict):
    recommendation_export_jobs: NotRequired[list[RecommendationExportJobDict]]
    next_token: NotRequired[str]
