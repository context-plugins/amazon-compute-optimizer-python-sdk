from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.export_idle_recommendations_error import (
    ExportIdleRecommendationsErrorBody,
    export_idle_recommendations_error_mapper,
)
from ..errors.export_license_recommendations_error import (
    ExportLicenseRecommendationsErrorBody,
    export_license_recommendations_error_mapper,
)
from ..errors.export_rds_database_recommendations_error import (
    ExportRdsDatabaseRecommendationsErrorBody,
    export_rds_database_recommendations_error_mapper,
)
from ..errors.get_enrollment_configuration_error import (
    GetEnrollmentConfigurationErrorBody,
    get_enrollment_configuration_error_mapper,
)
from ..errors.get_idle_recommendations_error import (
    GetIdleRecommendationsErrorBody,
    get_idle_recommendations_error_mapper,
)
from ..errors.get_license_recommendations_error import (
    GetLicenseRecommendationsErrorBody,
    get_license_recommendations_error_mapper,
)
from ..errors.get_rds_database_recommendation_projected_metrics_error import (
    GetRdsDatabaseRecommendationProjectedMetricsErrorBody,
    get_rds_database_recommendation_projected_metrics_error_mapper,
)
from ..errors.get_rds_database_recommendations_error import (
    GetRdsDatabaseRecommendationsErrorBody,
    get_rds_database_recommendations_error_mapper,
)
from ..errors.list_automation_event_steps_error import (
    ListAutomationEventStepsErrorBody,
    list_automation_event_steps_error_mapper,
)
from ..errors.list_automation_event_summaries_error import (
    ListAutomationEventSummariesErrorBody,
    list_automation_event_summaries_error_mapper,
)
from ..errors.list_automation_rule_preview_error import (
    ListAutomationRulePreviewErrorBody,
    list_automation_rule_preview_error_mapper,
)
from ..errors.list_automation_rule_preview_summaries_error import (
    ListAutomationRulePreviewSummariesErrorBody,
    list_automation_rule_preview_summaries_error_mapper,
)
from ..errors.list_recommended_action_summaries_error import (
    ListRecommendedActionSummariesErrorBody,
    list_recommended_action_summaries_error_mapper,
)
from ..errors.list_recommended_actions_error import (
    ListRecommendedActionsErrorBody,
    list_recommended_actions_error_mapper,
)
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.rollback_automation_event_error import (
    RollbackAutomationEventErrorBody,
    rollback_automation_event_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_enrollment_configuration_error import (
    UpdateEnrollmentConfigurationErrorBody,
    update_enrollment_configuration_error_mapper,
)
from ..models.enums.x_amz_target_aws_compute_optimizer_operations_api import (
    XAmzTargetAwsComputeOptimizerOperationsApiOrStr,
)
from ..models.enums.x_amz_target_export_idle_recommendations import XAmzTargetExportIdleRecommendationsOrStr
from ..models.enums.x_amz_target_export_license_recommendations import XAmzTargetExportLicenseRecommendationsOrStr
from ..models.enums.x_amz_target_export_rds_database_recommendations import (
    XAmzTargetExportRdsDatabaseRecommendationsOrStr,
)
from ..models.enums.x_amz_target_get_enrollment_configuration import XAmzTargetGetEnrollmentConfigurationOrStr
from ..models.enums.x_amz_target_get_idle_recommendations import XAmzTargetGetIdleRecommendationsOrStr
from ..models.enums.x_amz_target_get_license_recommendations import XAmzTargetGetLicenseRecommendationsOrStr
from ..models.enums.x_amz_target_get_rds_database_recommendation_projected_metrics import (
    XAmzTargetGetRdsDatabaseRecommendationProjectedMetricsOrStr,
)
from ..models.enums.x_amz_target_get_rds_database_recommendations import XAmzTargetGetRdsDatabaseRecommendationsOrStr
from ..models.enums.x_amz_target_list_automation_event_steps import XAmzTargetListAutomationEventStepsOrStr
from ..models.enums.x_amz_target_list_automation_event_summaries import XAmzTargetListAutomationEventSummariesOrStr
from ..models.enums.x_amz_target_list_automation_rule_preview import XAmzTargetListAutomationRulePreviewOrStr
from ..models.enums.x_amz_target_list_automation_rule_preview_summaries import (
    XAmzTargetListAutomationRulePreviewSummariesOrStr,
)
from ..models.enums.x_amz_target_list_recommended_action_summaries import XAmzTargetListRecommendedActionSummariesOrStr
from ..models.enums.x_amz_target_list_recommended_actions import XAmzTargetListRecommendedActionsOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_enrollment_configuration import XAmzTargetUpdateEnrollmentConfigurationOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def export_idle_recommendations(
        self,
        x_amz_target: XAmzTargetExportIdleRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Export optimization recommendations for your idle resources. Recommendations are exported in a
        comma-separated values (CSV) file, and its metadata in a JavaScript Object Notation (JSON) file, to an existing
        Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting
        Recommendations in the Compute Optimizer User Guide. You can have only one idle resource export job in progress
        per Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken; OptInRequiredException InternalServerException
                InvalidParameterValueException; LimitExceededException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.export_idle_recommendations(x_amz_target, request_options=request_options)
        )

    def export_license_recommendations(
        self,
        x_amz_target: XAmzTargetExportLicenseRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Export optimization recommendations for your licenses. Recommendations are exported in a comma-separated
        values (CSV) file, and its metadata in a JavaScript Object Notation (JSON) file, to an existing Amazon Simple
        Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting Recommendations in the
        Compute Optimizer User Guide. You can have only one license export job in progress per Amazon Web Services
        Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken; OptInRequiredException InternalServerException
                InvalidParameterValueException; LimitExceededException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.export_license_recommendations(x_amz_target, request_options=request_options)
        )

    def export_rds_database_recommendations(
        self,
        x_amz_target: XAmzTargetExportRdsDatabaseRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Export optimization recommendations for your Amazon Aurora and Amazon Relational Database Service (Amazon
        RDS) databases. Recommendations are exported in a comma-separated values (CSV) file, and its metadata in a
        JavaScript Object Notation (JSON) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you
        specify. For more information, see Exporting Recommendations in the Compute Optimizer User Guide. You can have
        only one Amazon Aurora or RDS export job in progress per Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken; OptInRequiredException InternalServerException
                InvalidParameterValueException; LimitExceededException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.export_rds_database_recommendations(x_amz_target, request_options=request_options)
        )

    def get_enrollment_configuration(
        self,
        x_amz_target: XAmzTargetGetEnrollmentConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the current enrollment configuration for Compute Optimizer Automation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_enrollment_configuration(x_amz_target, request_options=request_options)
        )

    def get_idle_recommendations(
        self,
        x_amz_target: XAmzTargetGetIdleRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns idle resource recommendations. Compute Optimizer generates recommendations for idle resources that
        meet a specific set of requirements. For more information, see Resource requirements in the Compute Optimizer
        User Guide

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken; OptInRequiredException InternalServerException
                InvalidParameterValueException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_idle_recommendations(x_amz_target, request_options=request_options))

    def get_license_recommendations(
        self,
        x_amz_target: XAmzTargetGetLicenseRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns license recommendations for Amazon EC2 instances that run on a specific license. Compute Optimizer
        generates recommendations for licenses that meet a specific set of requirements. For more information, see the
        Supported resources and requirements in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken; OptInRequiredException InternalServerException
                InvalidParameterValueException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_license_recommendations(x_amz_target, request_options=request_options)
        )

    def get_rds_database_recommendation_projected_metrics(
        self,
        x_amz_target: XAmzTargetGetRdsDatabaseRecommendationProjectedMetricsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the projected metrics of Aurora and RDS database recommendations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken; OptInRequiredException InternalServerException
                InvalidParameterValueException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_rds_database_recommendation_projected_metrics(
                x_amz_target, request_options=request_options
            ),
        )

    def get_rds_database_recommendations(
        self,
        x_amz_target: XAmzTargetGetRdsDatabaseRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Amazon Aurora and RDS database recommendations. Compute Optimizer generates recommendations for
        Amazon Aurora and RDS databases that meet a specific set of requirements. For more information, see the
        Supported resources and requirements in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken; OptInRequiredException InternalServerException
                InvalidParameterValueException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_rds_database_recommendations(x_amz_target, request_options=request_options)
        )

    def list_automation_event_steps(
        self,
        x_amz_target: XAmzTargetListAutomationEventStepsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the steps for a specific automation event. You can only list steps for events created within the past
        year.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_automation_event_steps(x_amz_target, request_options=request_options)
        )

    def list_automation_event_summaries(
        self,
        x_amz_target: XAmzTargetListAutomationEventSummariesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides a summary of automation events based on specified filters. Only events created within the past year
        will be included in the summary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_automation_event_summaries(x_amz_target, request_options=request_options)
        )

    def list_automation_rule_preview(
        self,
        x_amz_target: XAmzTargetListAutomationRulePreviewOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a preview of the recommended actions that match your Automation rule's configuration and criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_automation_rule_preview(x_amz_target, request_options=request_options)
        )

    def list_automation_rule_preview_summaries(
        self,
        x_amz_target: XAmzTargetListAutomationRulePreviewSummariesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a summary of the recommended actions that match your rule preview configuration and criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_automation_rule_preview_summaries(
                x_amz_target, request_options=request_options
            ),
        )

    def list_recommended_action_summaries(
        self,
        x_amz_target: XAmzTargetListRecommendedActionSummariesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides a summary of recommended actions based on specified filters. Management accounts and delegated
        administrators can retrieve recommended actions that include associated member accounts. You can associate a
        member account using AssociateAccounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_recommended_action_summaries(x_amz_target, request_options=request_options)
        )

    def list_recommended_actions(
        self,
        x_amz_target: XAmzTargetListRecommendedActionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the recommended actions based that match specified filters. Management accounts and delegated
        administrators can retrieve recommended actions that include associated member accounts. You can associate a
        member account using AssociateAccounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_recommended_actions(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the tags for a specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def rollback_automation_event(
        self,
        x_amz_target: XAmzTargetAwsComputeOptimizerOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Initiates a rollback for a completed automation event. Management accounts and delegated administrators can
        only initiate a rollback for events belonging to associated member accounts. You can associate a member account
        using AssociateAccounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException IdempotencyTokenInUseException;
                IdempotentParameterMismatchException InternalServerException InvalidParameterValueException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.rollback_automation_event(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds tags to the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException IdempotencyTokenInUseException;
                IdempotentParameterMismatchException InternalServerException InvalidParameterValueException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags from the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException IdempotencyTokenInUseException;
                IdempotentParameterMismatchException InternalServerException InvalidParameterValueException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def update_enrollment_configuration(
        self,
        x_amz_target: XAmzTargetUpdateEnrollmentConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates your account’s Compute Optimizer Automation enrollment configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException IdempotencyTokenInUseException;
                IdempotentParameterMismatchException InternalServerException InvalidParameterValueException;
                NotManagementAccountException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_enrollment_configuration(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def export_idle_recommendations(
        self,
        x_amz_target: XAmzTargetExportIdleRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Export optimization recommendations for your idle resources. Recommendations are exported in a
        comma-separated values (CSV) file, and its metadata in a JavaScript Object Notation (JSON) file, to an existing
        Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting
        Recommendations in the Compute Optimizer User Guide. You can have only one idle resource export job in progress
        per Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken; OptInRequiredException InternalServerException
                InvalidParameterValueException; LimitExceededException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.export_idle_recommendations(x_amz_target, request_options=request_options)
        )

    async def export_license_recommendations(
        self,
        x_amz_target: XAmzTargetExportLicenseRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Export optimization recommendations for your licenses. Recommendations are exported in a comma-separated
        values (CSV) file, and its metadata in a JavaScript Object Notation (JSON) file, to an existing Amazon Simple
        Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting Recommendations in the
        Compute Optimizer User Guide. You can have only one license export job in progress per Amazon Web Services
        Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken; OptInRequiredException InternalServerException
                InvalidParameterValueException; LimitExceededException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.export_license_recommendations(x_amz_target, request_options=request_options)
        )

    async def export_rds_database_recommendations(
        self,
        x_amz_target: XAmzTargetExportRdsDatabaseRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Export optimization recommendations for your Amazon Aurora and Amazon Relational Database Service (Amazon
        RDS) databases. Recommendations are exported in a comma-separated values (CSV) file, and its metadata in a
        JavaScript Object Notation (JSON) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you
        specify. For more information, see Exporting Recommendations in the Compute Optimizer User Guide. You can have
        only one Amazon Aurora or RDS export job in progress per Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken; OptInRequiredException InternalServerException
                InvalidParameterValueException; LimitExceededException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.export_rds_database_recommendations(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_enrollment_configuration(
        self,
        x_amz_target: XAmzTargetGetEnrollmentConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the current enrollment configuration for Compute Optimizer Automation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_enrollment_configuration(x_amz_target, request_options=request_options)
        )

    async def get_idle_recommendations(
        self,
        x_amz_target: XAmzTargetGetIdleRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns idle resource recommendations. Compute Optimizer generates recommendations for idle resources that
        meet a specific set of requirements. For more information, see Resource requirements in the Compute Optimizer
        User Guide

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken; OptInRequiredException InternalServerException
                InvalidParameterValueException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_idle_recommendations(x_amz_target, request_options=request_options)
        )

    async def get_license_recommendations(
        self,
        x_amz_target: XAmzTargetGetLicenseRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns license recommendations for Amazon EC2 instances that run on a specific license. Compute Optimizer
        generates recommendations for licenses that meet a specific set of requirements. For more information, see the
        Supported resources and requirements in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken; OptInRequiredException InternalServerException
                InvalidParameterValueException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_license_recommendations(x_amz_target, request_options=request_options)
        )

    async def get_rds_database_recommendation_projected_metrics(
        self,
        x_amz_target: XAmzTargetGetRdsDatabaseRecommendationProjectedMetricsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the projected metrics of Aurora and RDS database recommendations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken; OptInRequiredException InternalServerException
                InvalidParameterValueException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_rds_database_recommendation_projected_metrics(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_rds_database_recommendations(
        self,
        x_amz_target: XAmzTargetGetRdsDatabaseRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Amazon Aurora and RDS database recommendations. Compute Optimizer generates recommendations for
        Amazon Aurora and RDS databases that meet a specific set of requirements. For more information, see the
        Supported resources and requirements in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken; OptInRequiredException InternalServerException
                InvalidParameterValueException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_rds_database_recommendations(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_automation_event_steps(
        self,
        x_amz_target: XAmzTargetListAutomationEventStepsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the steps for a specific automation event. You can only list steps for events created within the past
        year.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_automation_event_steps(x_amz_target, request_options=request_options)
        )

    async def list_automation_event_summaries(
        self,
        x_amz_target: XAmzTargetListAutomationEventSummariesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides a summary of automation events based on specified filters. Only events created within the past year
        will be included in the summary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_automation_event_summaries(x_amz_target, request_options=request_options)
        )

    async def list_automation_rule_preview(
        self,
        x_amz_target: XAmzTargetListAutomationRulePreviewOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a preview of the recommended actions that match your Automation rule's configuration and criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_automation_rule_preview(x_amz_target, request_options=request_options)
        )

    async def list_automation_rule_preview_summaries(
        self,
        x_amz_target: XAmzTargetListAutomationRulePreviewSummariesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a summary of the recommended actions that match your rule preview configuration and criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_automation_rule_preview_summaries(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_recommended_action_summaries(
        self,
        x_amz_target: XAmzTargetListRecommendedActionSummariesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides a summary of recommended actions based on specified filters. Management accounts and delegated
        administrators can retrieve recommended actions that include associated member accounts. You can associate a
        member account using AssociateAccounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_recommended_action_summaries(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_recommended_actions(
        self,
        x_amz_target: XAmzTargetListRecommendedActionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the recommended actions based that match specified filters. Management accounts and delegated
        administrators can retrieve recommended actions that include associated member accounts. You can associate a
        member account using AssociateAccounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_recommended_actions(x_amz_target, request_options=request_options)
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags for a specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def rollback_automation_event(
        self,
        x_amz_target: XAmzTargetAwsComputeOptimizerOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Initiates a rollback for a completed automation event. Management accounts and delegated administrators can
        only initiate a rollback for events belonging to associated member accounts. You can associate a member account
        using AssociateAccounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException IdempotencyTokenInUseException;
                IdempotentParameterMismatchException InternalServerException InvalidParameterValueException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.rollback_automation_event(x_amz_target, request_options=request_options)
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds tags to the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException IdempotencyTokenInUseException;
                IdempotentParameterMismatchException InternalServerException InvalidParameterValueException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags from the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException IdempotencyTokenInUseException;
                IdempotentParameterMismatchException InternalServerException InvalidParameterValueException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def update_enrollment_configuration(
        self,
        x_amz_target: XAmzTargetUpdateEnrollmentConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates your account’s Compute Optimizer Automation enrollment configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException IdempotencyTokenInUseException;
                IdempotentParameterMismatchException InternalServerException InvalidParameterValueException;
                NotManagementAccountException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_enrollment_configuration(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def export_idle_recommendations(
        self,
        x_amz_target: XAmzTargetExportIdleRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportIdleRecommendationsErrorBody]:
        """Export optimization recommendations for your idle resources. Recommendations are exported in a
        comma-separated values (CSV) file, and its metadata in a JavaScript Object Notation (JSON) file, to an existing
        Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting
        Recommendations in the Compute Optimizer User Guide. You can have only one idle resource export job in progress
        per Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#ExportIdleRecommendations"
            ),
            headers=[
                param[XAmzTargetExportIdleRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=export_idle_recommendations_error_mapper,
            request_options=request_options,
        )

    def export_license_recommendations(
        self,
        x_amz_target: XAmzTargetExportLicenseRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportLicenseRecommendationsErrorBody]:
        """Export optimization recommendations for your licenses. Recommendations are exported in a comma-separated
        values (CSV) file, and its metadata in a JavaScript Object Notation (JSON) file, to an existing Amazon Simple
        Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting Recommendations in the
        Compute Optimizer User Guide. You can have only one license export job in progress per Amazon Web Services
        Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#ExportLicenseRecommendations"
            ),
            headers=[
                param[XAmzTargetExportLicenseRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=export_license_recommendations_error_mapper,
            request_options=request_options,
        )

    def export_rds_database_recommendations(
        self,
        x_amz_target: XAmzTargetExportRdsDatabaseRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportRdsDatabaseRecommendationsErrorBody]:
        """Export optimization recommendations for your Amazon Aurora and Amazon Relational Database Service (Amazon
        RDS) databases. Recommendations are exported in a comma-separated values (CSV) file, and its metadata in a
        JavaScript Object Notation (JSON) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you
        specify. For more information, see Exporting Recommendations in the Compute Optimizer User Guide. You can have
        only one Amazon Aurora or RDS export job in progress per Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#ExportRDSDatabaseRecommendations"
            ),
            headers=[
                param[XAmzTargetExportRdsDatabaseRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=export_rds_database_recommendations_error_mapper,
            request_options=request_options,
        )

    def get_enrollment_configuration(
        self,
        x_amz_target: XAmzTargetGetEnrollmentConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEnrollmentConfigurationErrorBody]:
        """Retrieves the current enrollment configuration for Compute Optimizer Automation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEnrollmentConfiguration"),
            headers=[
                param[XAmzTargetGetEnrollmentConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_enrollment_configuration_error_mapper,
            request_options=request_options,
        )

    def get_idle_recommendations(
        self,
        x_amz_target: XAmzTargetGetIdleRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetIdleRecommendationsErrorBody]:
        """Returns idle resource recommendations. Compute Optimizer generates recommendations for idle resources that
        meet a specific set of requirements. For more information, see Resource requirements in the Compute Optimizer
        User Guide

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetIdleRecommendations"
            ),
            headers=[
                param[XAmzTargetGetIdleRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_idle_recommendations_error_mapper,
            request_options=request_options,
        )

    def get_license_recommendations(
        self,
        x_amz_target: XAmzTargetGetLicenseRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLicenseRecommendationsErrorBody]:
        """Returns license recommendations for Amazon EC2 instances that run on a specific license. Compute Optimizer
        generates recommendations for licenses that meet a specific set of requirements. For more information, see the
        Supported resources and requirements in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetLicenseRecommendations"
            ),
            headers=[
                param[XAmzTargetGetLicenseRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_license_recommendations_error_mapper,
            request_options=request_options,
        )

    def get_rds_database_recommendation_projected_metrics(
        self,
        x_amz_target: XAmzTargetGetRdsDatabaseRecommendationProjectedMetricsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRdsDatabaseRecommendationProjectedMetricsErrorBody]:
        """Returns the projected metrics of Aurora and RDS database recommendations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetRDSDatabaseRecommendationProjectedMetrics"
            ),
            headers=[
                param[XAmzTargetGetRdsDatabaseRecommendationProjectedMetricsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_rds_database_recommendation_projected_metrics_error_mapper,
            request_options=request_options,
        )

    def get_rds_database_recommendations(
        self,
        x_amz_target: XAmzTargetGetRdsDatabaseRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRdsDatabaseRecommendationsErrorBody]:
        """Returns Amazon Aurora and RDS database recommendations. Compute Optimizer generates recommendations for
        Amazon Aurora and RDS databases that meet a specific set of requirements. For more information, see the
        Supported resources and requirements in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetRDSDatabaseRecommendations"
            ),
            headers=[
                param[XAmzTargetGetRdsDatabaseRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_rds_database_recommendations_error_mapper,
            request_options=request_options,
        )

    def list_automation_event_steps(
        self,
        x_amz_target: XAmzTargetListAutomationEventStepsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAutomationEventStepsErrorBody]:
        """Lists the steps for a specific automation event. You can only list steps for events created within the past
        year.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAutomationEventSteps"),
            headers=[
                param[XAmzTargetListAutomationEventStepsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_automation_event_steps_error_mapper,
            request_options=request_options,
        )

    def list_automation_event_summaries(
        self,
        x_amz_target: XAmzTargetListAutomationEventSummariesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAutomationEventSummariesErrorBody]:
        """Provides a summary of automation events based on specified filters. Only events created within the past year
        will be included in the summary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAutomationEventSummaries"),
            headers=[
                param[XAmzTargetListAutomationEventSummariesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_automation_event_summaries_error_mapper,
            request_options=request_options,
        )

    def list_automation_rule_preview(
        self,
        x_amz_target: XAmzTargetListAutomationRulePreviewOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAutomationRulePreviewErrorBody]:
        """Returns a preview of the recommended actions that match your Automation rule's configuration and criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAutomationRulePreview"),
            headers=[
                param[XAmzTargetListAutomationRulePreviewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_automation_rule_preview_error_mapper,
            request_options=request_options,
        )

    def list_automation_rule_preview_summaries(
        self,
        x_amz_target: XAmzTargetListAutomationRulePreviewSummariesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAutomationRulePreviewSummariesErrorBody]:
        """Returns a summary of the recommended actions that match your rule preview configuration and criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAutomationRulePreviewSummaries"),
            headers=[
                param[XAmzTargetListAutomationRulePreviewSummariesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_automation_rule_preview_summaries_error_mapper,
            request_options=request_options,
        )

    def list_recommended_action_summaries(
        self,
        x_amz_target: XAmzTargetListRecommendedActionSummariesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRecommendedActionSummariesErrorBody]:
        """Provides a summary of recommended actions based on specified filters. Management accounts and delegated
        administrators can retrieve recommended actions that include associated member accounts. You can associate a
        member account using AssociateAccounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRecommendedActionSummaries"),
            headers=[
                param[XAmzTargetListRecommendedActionSummariesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_recommended_action_summaries_error_mapper,
            request_options=request_options,
        )

    def list_recommended_actions(
        self,
        x_amz_target: XAmzTargetListRecommendedActionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRecommendedActionsErrorBody]:
        """Lists the recommended actions based that match specified filters. Management accounts and delegated
        administrators can retrieve recommended actions that include associated member accounts. You can associate a
        member account using AssociateAccounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRecommendedActions"),
            headers=[
                param[XAmzTargetListRecommendedActionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_recommended_actions_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists the tags for a specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def rollback_automation_event(
        self,
        x_amz_target: XAmzTargetAwsComputeOptimizerOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RollbackAutomationEventErrorBody]:
        """Initiates a rollback for a completed automation event. Management accounts and delegated administrators can
        only initiate a rollback for events belonging to associated member accounts. You can associate a member account
        using AssociateAccounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RollbackAutomationEvent"),
            headers=[
                param[XAmzTargetAwsComputeOptimizerOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=rollback_automation_event_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds tags to the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes tags from the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_enrollment_configuration(
        self,
        x_amz_target: XAmzTargetUpdateEnrollmentConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateEnrollmentConfigurationErrorBody]:
        """Updates your account’s Compute Optimizer Automation enrollment configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateEnrollmentConfiguration"),
            headers=[
                param[XAmzTargetUpdateEnrollmentConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_enrollment_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def export_idle_recommendations(
        self,
        x_amz_target: XAmzTargetExportIdleRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportIdleRecommendationsErrorBody]:
        """Export optimization recommendations for your idle resources. Recommendations are exported in a
        comma-separated values (CSV) file, and its metadata in a JavaScript Object Notation (JSON) file, to an existing
        Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting
        Recommendations in the Compute Optimizer User Guide. You can have only one idle resource export job in progress
        per Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#ExportIdleRecommendations"
            ),
            headers=[
                param[XAmzTargetExportIdleRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=export_idle_recommendations_error_mapper,
            request_options=request_options,
        )

    async def export_license_recommendations(
        self,
        x_amz_target: XAmzTargetExportLicenseRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportLicenseRecommendationsErrorBody]:
        """Export optimization recommendations for your licenses. Recommendations are exported in a comma-separated
        values (CSV) file, and its metadata in a JavaScript Object Notation (JSON) file, to an existing Amazon Simple
        Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting Recommendations in the
        Compute Optimizer User Guide. You can have only one license export job in progress per Amazon Web Services
        Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#ExportLicenseRecommendations"
            ),
            headers=[
                param[XAmzTargetExportLicenseRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=export_license_recommendations_error_mapper,
            request_options=request_options,
        )

    async def export_rds_database_recommendations(
        self,
        x_amz_target: XAmzTargetExportRdsDatabaseRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportRdsDatabaseRecommendationsErrorBody]:
        """Export optimization recommendations for your Amazon Aurora and Amazon Relational Database Service (Amazon
        RDS) databases. Recommendations are exported in a comma-separated values (CSV) file, and its metadata in a
        JavaScript Object Notation (JSON) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you
        specify. For more information, see Exporting Recommendations in the Compute Optimizer User Guide. You can have
        only one Amazon Aurora or RDS export job in progress per Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#ExportRDSDatabaseRecommendations"
            ),
            headers=[
                param[XAmzTargetExportRdsDatabaseRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=export_rds_database_recommendations_error_mapper,
            request_options=request_options,
        )

    async def get_enrollment_configuration(
        self,
        x_amz_target: XAmzTargetGetEnrollmentConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEnrollmentConfigurationErrorBody]:
        """Retrieves the current enrollment configuration for Compute Optimizer Automation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEnrollmentConfiguration"),
            headers=[
                param[XAmzTargetGetEnrollmentConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_enrollment_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_idle_recommendations(
        self,
        x_amz_target: XAmzTargetGetIdleRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetIdleRecommendationsErrorBody]:
        """Returns idle resource recommendations. Compute Optimizer generates recommendations for idle resources that
        meet a specific set of requirements. For more information, see Resource requirements in the Compute Optimizer
        User Guide

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetIdleRecommendations"
            ),
            headers=[
                param[XAmzTargetGetIdleRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_idle_recommendations_error_mapper,
            request_options=request_options,
        )

    async def get_license_recommendations(
        self,
        x_amz_target: XAmzTargetGetLicenseRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLicenseRecommendationsErrorBody]:
        """Returns license recommendations for Amazon EC2 instances that run on a specific license. Compute Optimizer
        generates recommendations for licenses that meet a specific set of requirements. For more information, see the
        Supported resources and requirements in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetLicenseRecommendations"
            ),
            headers=[
                param[XAmzTargetGetLicenseRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_license_recommendations_error_mapper,
            request_options=request_options,
        )

    async def get_rds_database_recommendation_projected_metrics(
        self,
        x_amz_target: XAmzTargetGetRdsDatabaseRecommendationProjectedMetricsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRdsDatabaseRecommendationProjectedMetricsErrorBody]:
        """Returns the projected metrics of Aurora and RDS database recommendations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetRDSDatabaseRecommendationProjectedMetrics"
            ),
            headers=[
                param[XAmzTargetGetRdsDatabaseRecommendationProjectedMetricsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_rds_database_recommendation_projected_metrics_error_mapper,
            request_options=request_options,
        )

    async def get_rds_database_recommendations(
        self,
        x_amz_target: XAmzTargetGetRdsDatabaseRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRdsDatabaseRecommendationsErrorBody]:
        """Returns Amazon Aurora and RDS database recommendations. Compute Optimizer generates recommendations for
        Amazon Aurora and RDS databases that meet a specific set of requirements. For more information, see the
        Supported resources and requirements in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetRDSDatabaseRecommendations"
            ),
            headers=[
                param[XAmzTargetGetRdsDatabaseRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_rds_database_recommendations_error_mapper,
            request_options=request_options,
        )

    async def list_automation_event_steps(
        self,
        x_amz_target: XAmzTargetListAutomationEventStepsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAutomationEventStepsErrorBody]:
        """Lists the steps for a specific automation event. You can only list steps for events created within the past
        year.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAutomationEventSteps"),
            headers=[
                param[XAmzTargetListAutomationEventStepsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_automation_event_steps_error_mapper,
            request_options=request_options,
        )

    async def list_automation_event_summaries(
        self,
        x_amz_target: XAmzTargetListAutomationEventSummariesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAutomationEventSummariesErrorBody]:
        """Provides a summary of automation events based on specified filters. Only events created within the past year
        will be included in the summary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAutomationEventSummaries"),
            headers=[
                param[XAmzTargetListAutomationEventSummariesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_automation_event_summaries_error_mapper,
            request_options=request_options,
        )

    async def list_automation_rule_preview(
        self,
        x_amz_target: XAmzTargetListAutomationRulePreviewOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAutomationRulePreviewErrorBody]:
        """Returns a preview of the recommended actions that match your Automation rule's configuration and criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAutomationRulePreview"),
            headers=[
                param[XAmzTargetListAutomationRulePreviewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_automation_rule_preview_error_mapper,
            request_options=request_options,
        )

    async def list_automation_rule_preview_summaries(
        self,
        x_amz_target: XAmzTargetListAutomationRulePreviewSummariesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAutomationRulePreviewSummariesErrorBody]:
        """Returns a summary of the recommended actions that match your rule preview configuration and criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAutomationRulePreviewSummaries"),
            headers=[
                param[XAmzTargetListAutomationRulePreviewSummariesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_automation_rule_preview_summaries_error_mapper,
            request_options=request_options,
        )

    async def list_recommended_action_summaries(
        self,
        x_amz_target: XAmzTargetListRecommendedActionSummariesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRecommendedActionSummariesErrorBody]:
        """Provides a summary of recommended actions based on specified filters. Management accounts and delegated
        administrators can retrieve recommended actions that include associated member accounts. You can associate a
        member account using AssociateAccounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRecommendedActionSummaries"),
            headers=[
                param[XAmzTargetListRecommendedActionSummariesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_recommended_action_summaries_error_mapper,
            request_options=request_options,
        )

    async def list_recommended_actions(
        self,
        x_amz_target: XAmzTargetListRecommendedActionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRecommendedActionsErrorBody]:
        """Lists the recommended actions based that match specified filters. Management accounts and delegated
        administrators can retrieve recommended actions that include associated member accounts. You can associate a
        member account using AssociateAccounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRecommendedActions"),
            headers=[
                param[XAmzTargetListRecommendedActionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_recommended_actions_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists the tags for a specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def rollback_automation_event(
        self,
        x_amz_target: XAmzTargetAwsComputeOptimizerOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RollbackAutomationEventErrorBody]:
        """Initiates a rollback for a completed automation event. Management accounts and delegated administrators can
        only initiate a rollback for events belonging to associated member accounts. You can associate a member account
        using AssociateAccounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RollbackAutomationEvent"),
            headers=[
                param[XAmzTargetAwsComputeOptimizerOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=rollback_automation_event_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds tags to the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes tags from the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_enrollment_configuration(
        self,
        x_amz_target: XAmzTargetUpdateEnrollmentConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateEnrollmentConfigurationErrorBody]:
        """Updates your account’s Compute Optimizer Automation enrollment configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateEnrollmentConfiguration"),
            headers=[
                param[XAmzTargetUpdateEnrollmentConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_enrollment_configuration_error_mapper,
            request_options=request_options,
        )
