from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.fields_to_export_export_lambda_function_recommendations_request import (
    FieldsToExportExportLambdaFunctionRecommendationsRequestOrStr,
)
from .enums.file_format import FileFormatOrStr
from .lambda_function_recommendation_filter import (
    LambdaFunctionRecommendationFilter,
    LambdaFunctionRecommendationFilterDict,
)
from .s3_destination_config import S3DestinationConfig, S3DestinationConfigDict


class ExportLambdaFunctionRecommendationsRequest(SdkBaseModel):
    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """The IDs of the Amazon Web Services accounts for which to export Lambda function recommendations. If your account
    is the management account of an organization, use this parameter to specify the member account for which you want to
    export recommendations. This parameter cannot be specified together with the include member accounts parameter. The
    parameters are mutually exclusive. Recommendations for member accounts are not included in the export if this
    parameter, or the include member accounts parameter, is omitted. You can specify multiple account IDs per
    request."""

    filters: Optional[list[LambdaFunctionRecommendationFilter]] = UNSET
    """An array of objects to specify a filter that exports a more specific set of Lambda function recommendations."""

    fields_to_export: Optional[list[FieldsToExportExportLambdaFunctionRecommendationsRequestOrStr]] = Field(
        default=UNSET, alias="fieldsToExport"
    )
    """The recommendations data to include in the export file. For more information about the fields that can be
    exported, see Exported files in the Compute Optimizer User Guide."""

    s3_destination_config: S3DestinationConfig = Field(alias="s3DestinationConfig")
    file_format: Optional[FileFormatOrStr] = Field(default=UNSET, alias="fileFormat")
    """The format of the export file. The only export file format currently supported is Csv."""

    include_member_accounts: Optional[bool] = Field(default=UNSET, alias="includeMemberAccounts")
    """Indicates whether to include recommendations for resources in all member accounts of the organization if your
    account is the management account of an organization. The member accounts must also be opted in to Compute
    Optimizer, and trusted access for Compute Optimizer must be enabled in the organization account. For more
    information, see Compute Optimizer and Amazon Web Services Organizations trusted access in the Compute Optimizer
    User Guide. Recommendations for member accounts of the organization are not included in the export file if this
    parameter is omitted. This parameter cannot be speci"""


class ExportLambdaFunctionRecommendationsRequestDict(TypedDict):
    account_ids: NotRequired[list[str]]
    filters: NotRequired[list[LambdaFunctionRecommendationFilterDict]]
    fields_to_export: NotRequired[list[FieldsToExportExportLambdaFunctionRecommendationsRequestOrStr]]
    s3_destination_config: S3DestinationConfigDict
    file_format: NotRequired[FileFormatOrStr]
    include_member_accounts: NotRequired[bool]
