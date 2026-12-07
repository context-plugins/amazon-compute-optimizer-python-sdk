from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_type_recommendation_export_job import ResourceTypeRecommendationExportJobOrStr
from .enums.status_recommendation_export_job import StatusRecommendationExportJobOrStr
from .export_destination import ExportDestination, ExportDestinationDict


class RecommendationExportJob(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The identification number of the export job."""

    destination: Optional[ExportDestination] = UNSET
    resource_type: Optional[ResourceTypeRecommendationExportJobOrStr] = Field(default=UNSET, alias="resourceType")
    """The resource type of the exported recommendations."""

    status: Optional[StatusRecommendationExportJobOrStr] = UNSET
    """The status of the export job."""

    creation_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTimestamp")
    """The timestamp of when the export job was created."""

    last_updated_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedTimestamp")
    """The timestamp of when the export job was last updated."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason for an export job failure."""


class RecommendationExportJobDict(TypedDict):
    job_id: NotRequired[str]
    destination: NotRequired[ExportDestinationDict]
    resource_type: NotRequired[ResourceTypeRecommendationExportJobOrStr]
    status: NotRequired[StatusRecommendationExportJobOrStr]
    creation_timestamp: NotRequired[RFC3339DateTime]
    last_updated_timestamp: NotRequired[RFC3339DateTime]
    failure_reason: NotRequired[str]
