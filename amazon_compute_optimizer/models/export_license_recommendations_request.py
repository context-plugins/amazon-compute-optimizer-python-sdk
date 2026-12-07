from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.fields_to_export_export_license_recommendations_request import (
    FieldsToExportExportLicenseRecommendationsRequestOrStr,
)
from .enums.file_format_export_license_recommendations_request import FileFormatExportLicenseRecommendationsRequestOrStr
from .license_recommendation_filter import LicenseRecommendationFilter, LicenseRecommendationFilterDict
from .s3_destination_config import S3DestinationConfig, S3DestinationConfigDict


class ExportLicenseRecommendationsRequest(SdkBaseModel):
    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """The IDs of the Amazon Web Services accounts for which to export license recommendations. If your account is the
    management account of an organization, use this parameter to specify the member account for which you want to export
    recommendations. This parameter can't be specified together with the include member accounts parameter. The
    parameters are mutually exclusive. If this parameter is omitted, recommendations for member accounts aren't included
    in the export. You can specify multiple account IDs per request."""

    filters: Optional[list[LicenseRecommendationFilter]] = UNSET
    """An array of objects to specify a filter that exports a more specific set of license recommendations."""

    fields_to_export: Optional[list[FieldsToExportExportLicenseRecommendationsRequestOrStr]] = Field(
        default=UNSET, alias="fieldsToExport"
    )
    """The recommendations data to include in the export file. For more information about the fields that can be
    exported, see Exported files in the Compute Optimizer User Guide."""

    s3_destination_config: S3DestinationConfig = Field(alias="s3DestinationConfig")
    file_format: Optional[FileFormatExportLicenseRecommendationsRequestOrStr] = Field(default=UNSET, alias="fileFormat")
    """The format of the export file. A CSV file is the only export format currently supported."""

    include_member_accounts: Optional[bool] = Field(default=UNSET, alias="includeMemberAccounts")
    """Indicates whether to include recommendations for resources in all member accounts of the organization if your
    account is the management account of an organization. The member accounts must also be opted in to Compute
    Optimizer, and trusted access for Compute Optimizer must be enabled in the organization account. For more
    information, see Compute Optimizer and Amazon Web Services Organizations trusted access in the Compute Optimizer
    User Guide. If this parameter is omitted, recommendations for member accounts of the organization aren't included in
    the export file . This parameter cannot be spec"""


class ExportLicenseRecommendationsRequestDict(TypedDict):
    account_ids: NotRequired[list[str]]
    filters: NotRequired[list[LicenseRecommendationFilterDict]]
    fields_to_export: NotRequired[list[FieldsToExportExportLicenseRecommendationsRequestOrStr]]
    s3_destination_config: S3DestinationConfigDict
    file_format: NotRequired[FileFormatExportLicenseRecommendationsRequestOrStr]
    include_member_accounts: NotRequired[bool]
