from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.fields_to_export_export_rds_database_recommendations_request import (
    FieldsToExportExportRdsDatabaseRecommendationsRequestOrStr,
)
from .enums.file_format_export_ecs_service_recommendations_request import (
    FileFormatExportEcsServiceRecommendationsRequestOrStr,
)
from .rdsdb_recommendation_filter import RdsdbRecommendationFilter, RdsdbRecommendationFilterDict
from .recommendation_preferences import RecommendationPreferences, RecommendationPreferencesDict
from .s3_destination_config import S3DestinationConfig, S3DestinationConfigDict


class ExportRdsDatabaseRecommendationsRequest(SdkBaseModel):
    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """The Amazon Web Services account IDs for the export Amazon Aurora and RDS database recommendations. If your
    account is the management account or the delegated administrator of an organization, use this parameter to specify
    the member account you want to export recommendations to. This parameter can't be specified together with the
    include member accounts parameter. The parameters are mutually exclusive. If this parameter or the include member
    accounts parameter is omitted, the recommendations for member accounts aren't included in the export. You can
    specify multiple account IDs per request."""

    filters: Optional[list[RdsdbRecommendationFilter]] = UNSET
    """An array of objects to specify a filter that exports a more specific set of Amazon Aurora and RDS
    recommendations."""

    fields_to_export: Optional[list[FieldsToExportExportRdsDatabaseRecommendationsRequestOrStr]] = Field(
        default=UNSET, alias="fieldsToExport"
    )
    """The recommendations data to include in the export file. For more information about the fields that can be
    exported, see Exported files in the Compute Optimizer User Guide."""

    s3_destination_config: S3DestinationConfig = Field(alias="s3DestinationConfig")
    file_format: Optional[FileFormatExportEcsServiceRecommendationsRequestOrStr] = Field(
        default=UNSET, alias="fileFormat"
    )
    """The format of the export file. The CSV file is the only export file format currently supported."""

    include_member_accounts: Optional[bool] = Field(default=UNSET, alias="includeMemberAccounts")
    """If your account is the management account or the delegated administrator of an organization, this parameter
    indicates whether to include recommendations for resources in all member accounts of the organization. The member
    accounts must also be opted in to Compute Optimizer, and trusted access for Compute Optimizer must be enabled in the
    organization account. For more information, see Compute Optimizer and Amazon Web Services Organizations trusted
    access in the Compute Optimizer User Guide. If this parameter is omitted, recommendations for member accounts of the
    organization aren't included in"""

    recommendation_preferences: Optional[RecommendationPreferences] = Field(
        default=UNSET, alias="recommendationPreferences"
    )


class ExportRdsDatabaseRecommendationsRequestDict(TypedDict):
    account_ids: NotRequired[list[str]]
    filters: NotRequired[list[RdsdbRecommendationFilterDict]]
    fields_to_export: NotRequired[list[FieldsToExportExportRdsDatabaseRecommendationsRequestOrStr]]
    s3_destination_config: S3DestinationConfigDict
    file_format: NotRequired[FileFormatExportEcsServiceRecommendationsRequestOrStr]
    include_member_accounts: NotRequired[bool]
    recommendation_preferences: NotRequired[RecommendationPreferencesDict]
