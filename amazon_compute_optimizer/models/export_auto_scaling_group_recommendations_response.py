from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_destination import S3Destination, S3DestinationDict


class ExportAutoScalingGroupRecommendationsResponse(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The identification number of the export job. Use the DescribeRecommendationExportJobs action, and specify the job
    ID to view the status of an export job."""

    s3_destination: Optional[S3Destination] = Field(default=UNSET, alias="s3Destination")


class ExportAutoScalingGroupRecommendationsResponseDict(TypedDict):
    job_id: NotRequired[str]
    s3_destination: NotRequired[S3DestinationDict]
