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
from ..errors.delete_recommendation_preferences_error import (
    DeleteRecommendationPreferencesErrorBody,
    delete_recommendation_preferences_error_mapper,
)
from ..errors.describe_recommendation_export_jobs_error import (
    DescribeRecommendationExportJobsErrorBody,
    describe_recommendation_export_jobs_error_mapper,
)
from ..errors.export_auto_scaling_group_recommendations_error import (
    ExportAutoScalingGroupRecommendationsErrorBody,
    export_auto_scaling_group_recommendations_error_mapper,
)
from ..errors.export_ebs_volume_recommendations_error import (
    ExportEbsVolumeRecommendationsErrorBody,
    export_ebs_volume_recommendations_error_mapper,
)
from ..errors.export_ec2_instance_recommendations_error import (
    ExportEc2InstanceRecommendationsErrorBody,
    export_ec2_instance_recommendations_error_mapper,
)
from ..errors.export_ecs_service_recommendations_error import (
    ExportEcsServiceRecommendationsErrorBody,
    export_ecs_service_recommendations_error_mapper,
)
from ..errors.export_lambda_function_recommendations_error import (
    ExportLambdaFunctionRecommendationsErrorBody,
    export_lambda_function_recommendations_error_mapper,
)
from ..errors.get_auto_scaling_group_recommendations_error import (
    GetAutoScalingGroupRecommendationsErrorBody,
    get_auto_scaling_group_recommendations_error_mapper,
)
from ..errors.get_ebs_volume_recommendations_error import (
    GetEbsVolumeRecommendationsErrorBody,
    get_ebs_volume_recommendations_error_mapper,
)
from ..errors.get_ec2_instance_recommendations_error import (
    GetEc2InstanceRecommendationsErrorBody,
    get_ec2_instance_recommendations_error_mapper,
)
from ..errors.get_ec2_recommendation_projected_metrics_error import (
    GetEc2RecommendationProjectedMetricsErrorBody,
    get_ec2_recommendation_projected_metrics_error_mapper,
)
from ..errors.get_ecs_service_recommendation_projected_metrics_error import (
    GetEcsServiceRecommendationProjectedMetricsErrorBody,
    get_ecs_service_recommendation_projected_metrics_error_mapper,
)
from ..errors.get_ecs_service_recommendations_error import (
    GetEcsServiceRecommendationsErrorBody,
    get_ecs_service_recommendations_error_mapper,
)
from ..errors.get_effective_recommendation_preferences_error import (
    GetEffectiveRecommendationPreferencesErrorBody,
    get_effective_recommendation_preferences_error_mapper,
)
from ..errors.get_enrollment_status_error import GetEnrollmentStatusErrorBody, get_enrollment_status_error_mapper
from ..errors.get_enrollment_statuses_for_organization_error import (
    GetEnrollmentStatusesForOrganizationErrorBody,
    get_enrollment_statuses_for_organization_error_mapper,
)
from ..errors.get_lambda_function_recommendations_error import (
    GetLambdaFunctionRecommendationsErrorBody,
    get_lambda_function_recommendations_error_mapper,
)
from ..errors.get_recommendation_preferences_error import (
    GetRecommendationPreferencesErrorBody,
    get_recommendation_preferences_error_mapper,
)
from ..errors.get_recommendation_summaries_error import (
    GetRecommendationSummariesErrorBody,
    get_recommendation_summaries_error_mapper,
)
from ..errors.put_recommendation_preferences_error import (
    PutRecommendationPreferencesErrorBody,
    put_recommendation_preferences_error_mapper,
)
from ..errors.update_enrollment_status_error import (
    UpdateEnrollmentStatusErrorBody,
    update_enrollment_status_error_mapper,
)
from ..models.enums.x_amz_target_aws_compute_optimizer_aws_compute_optimizer_api import (
    XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApiOrStr,
)
from ..models.enums.x_amz_target_describe_recommendation_export_jobs import (
    XAmzTargetDescribeRecommendationExportJobsOrStr,
)
from ..models.enums.x_amz_target_export_auto_scaling_group_recommendations import (
    XAmzTargetExportAutoScalingGroupRecommendationsOrStr,
)
from ..models.enums.x_amz_target_export_ebs_volume_recommendations import XAmzTargetExportEbsVolumeRecommendationsOrStr
from ..models.enums.x_amz_target_export_ec2_instance_recommendations import (
    XAmzTargetExportEc2InstanceRecommendationsOrStr,
)
from ..models.enums.x_amz_target_export_ecs_service_recommendations import (
    XAmzTargetExportEcsServiceRecommendationsOrStr,
)
from ..models.enums.x_amz_target_export_lambda_function_recommendations import (
    XAmzTargetExportLambdaFunctionRecommendationsOrStr,
)
from ..models.enums.x_amz_target_get_auto_scaling_group_recommendations import (
    XAmzTargetGetAutoScalingGroupRecommendationsOrStr,
)
from ..models.enums.x_amz_target_get_ebs_volume_recommendations import XAmzTargetGetEbsVolumeRecommendationsOrStr
from ..models.enums.x_amz_target_get_ec2_instance_recommendations import XAmzTargetGetEc2InstanceRecommendationsOrStr
from ..models.enums.x_amz_target_get_ec2_recommendation_projected_metrics import (
    XAmzTargetGetEc2RecommendationProjectedMetricsOrStr,
)
from ..models.enums.x_amz_target_get_ecs_service_recommendation_projected_metrics import (
    XAmzTargetGetEcsServiceRecommendationProjectedMetricsOrStr,
)
from ..models.enums.x_amz_target_get_ecs_service_recommendations import XAmzTargetGetEcsServiceRecommendationsOrStr
from ..models.enums.x_amz_target_get_effective_recommendation_preferences import (
    XAmzTargetGetEffectiveRecommendationPreferencesOrStr,
)
from ..models.enums.x_amz_target_get_enrollment_status import XAmzTargetGetEnrollmentStatusOrStr
from ..models.enums.x_amz_target_get_enrollment_statuses_for_organization import (
    XAmzTargetGetEnrollmentStatusesForOrganizationOrStr,
)
from ..models.enums.x_amz_target_get_lambda_function_recommendations import (
    XAmzTargetGetLambdaFunctionRecommendationsOrStr,
)
from ..models.enums.x_amz_target_get_recommendation_preferences import XAmzTargetGetRecommendationPreferencesOrStr
from ..models.enums.x_amz_target_get_recommendation_summaries import XAmzTargetGetRecommendationSummariesOrStr
from ..models.enums.x_amz_target_put_recommendation_preferences import XAmzTargetPutRecommendationPreferencesOrStr
from ..models.enums.x_amz_target_update_enrollment_status import XAmzTargetUpdateEnrollmentStatusOrStr
from ..server.server import Server


class AwsComputeOptimizer:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AwsComputeOptimizerWithRawResponse(client, server, auth)

    def delete_recommendation_preferences(
        self,
        x_amz_target: XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a recommendation preference, such as enhanced infrastructure metrics. For more information, see
        Activating enhanced infrastructure metrics in the Compute Optimizer User Guide.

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
            self._with_raw_response.delete_recommendation_preferences(x_amz_target, request_options=request_options)
        )

    def describe_recommendation_export_jobs(
        self,
        x_amz_target: XAmzTargetDescribeRecommendationExportJobsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes recommendation export jobs created in the last seven days. Use the
        ExportAutoScalingGroupRecommendations or ExportEC2InstanceRecommendations actions to request an export of your
        recommendations. Then use the DescribeRecommendationExportJobs action to view your export jobs.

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
            self._with_raw_response.describe_recommendation_export_jobs(x_amz_target, request_options=request_options)
        )

    def export_auto_scaling_group_recommendations(
        self,
        x_amz_target: XAmzTargetExportAutoScalingGroupRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Exports optimization recommendations for Auto Scaling groups. Recommendations are exported in a
        comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an
        existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting
        Recommendations in the Compute Optimizer User Guide. You can have only one Auto Scaling group export job in
        progress per Amazon Web Services Region.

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
            self._with_raw_response.export_auto_scaling_group_recommendations(
                x_amz_target, request_options=request_options
            ),
        )

    def export_ebs_volume_recommendations(
        self,
        x_amz_target: XAmzTargetExportEbsVolumeRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Exports optimization recommendations for Amazon EBS volumes. Recommendations are exported in a
        comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an
        existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting
        Recommendations in the Compute Optimizer User Guide. You can have only one Amazon EBS volume export job in
        progress per Amazon Web Services Region.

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
            self._with_raw_response.export_ebs_volume_recommendations(x_amz_target, request_options=request_options)
        )

    def export_ec2_instance_recommendations(
        self,
        x_amz_target: XAmzTargetExportEc2InstanceRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Exports optimization recommendations for Amazon EC2 instances. Recommendations are exported in a
        comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an
        existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting
        Recommendations in the Compute Optimizer User Guide. You can have only one Amazon EC2 instance export job in
        progress per Amazon Web Services Region.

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
            self._with_raw_response.export_ec2_instance_recommendations(x_amz_target, request_options=request_options)
        )

    def export_ecs_service_recommendations(
        self,
        x_amz_target: XAmzTargetExportEcsServiceRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Exports optimization recommendations for Amazon ECS services on Fargate. Recommendations are exported in a
        CSV file, and its metadata in a JSON file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that
        you specify. For more information, see Exporting Recommendations in the Compute Optimizer User Guide. You can
        only have one Amazon ECS service export job in progress per Amazon Web Services Region.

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
            self._with_raw_response.export_ecs_service_recommendations(x_amz_target, request_options=request_options)
        )

    def export_lambda_function_recommendations(
        self,
        x_amz_target: XAmzTargetExportLambdaFunctionRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Exports optimization recommendations for Lambda functions. Recommendations are exported in a comma-separated
        values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an existing Amazon
        Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting Recommendations
        in the Compute Optimizer User Guide. You can have only one Lambda function export job in progress per Amazon Web
        Services Region.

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
            self._with_raw_response.export_lambda_function_recommendations(
                x_amz_target, request_options=request_options
            ),
        )

    def get_auto_scaling_group_recommendations(
        self,
        x_amz_target: XAmzTargetGetAutoScalingGroupRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Auto Scaling group recommendations. Compute Optimizer generates recommendations for Amazon EC2 Auto
        Scaling groups that meet a specific set of requirements. For more information, see the Supported resources and
        requirements in the Compute Optimizer User Guide.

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
            self._with_raw_response.get_auto_scaling_group_recommendations(
                x_amz_target, request_options=request_options
            ),
        )

    def get_ebs_volume_recommendations(
        self,
        x_amz_target: XAmzTargetGetEbsVolumeRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Amazon Elastic Block Store (Amazon EBS) volume recommendations. Compute Optimizer generates
        recommendations for Amazon EBS volumes that meet a specific set of requirements. For more information, see the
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
            self._with_raw_response.get_ebs_volume_recommendations(x_amz_target, request_options=request_options)
        )

    def get_ec2_instance_recommendations(
        self,
        x_amz_target: XAmzTargetGetEc2InstanceRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Amazon EC2 instance recommendations. Compute Optimizer generates recommendations for Amazon Elastic
        Compute Cloud (Amazon EC2) instances that meet a specific set of requirements. For more information, see the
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
            self._with_raw_response.get_ec2_instance_recommendations(x_amz_target, request_options=request_options)
        )

    def get_ec2_recommendation_projected_metrics(
        self,
        x_amz_target: XAmzTargetGetEc2RecommendationProjectedMetricsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the projected utilization metrics of Amazon EC2 instance recommendations. The Cpu and Memory metrics
        are the only projected utilization metrics returned when you run this action. Additionally, the Memory metric is
        returned only for resources that have the unified CloudWatch agent installed on them. For more information, see
        Enabling Memory Utilization with the CloudWatch Agent.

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
            self._with_raw_response.get_ec2_recommendation_projected_metrics(
                x_amz_target, request_options=request_options
            ),
        )

    def get_ecs_service_recommendation_projected_metrics(
        self,
        x_amz_target: XAmzTargetGetEcsServiceRecommendationProjectedMetricsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the projected metrics of Amazon ECS service recommendations.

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
            self._with_raw_response.get_ecs_service_recommendation_projected_metrics(
                x_amz_target, request_options=request_options
            ),
        )

    def get_ecs_service_recommendations(
        self,
        x_amz_target: XAmzTargetGetEcsServiceRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Amazon ECS service recommendations. Compute Optimizer generates recommendations for Amazon ECS
        services on Fargate that meet a specific set of requirements. For more information, see the Supported resources
        and requirements in the Compute Optimizer User Guide.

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
            self._with_raw_response.get_ecs_service_recommendations(x_amz_target, request_options=request_options)
        )

    def get_effective_recommendation_preferences(
        self,
        x_amz_target: XAmzTargetGetEffectiveRecommendationPreferencesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the recommendation preferences that are in effect for a given resource, such as enhanced
        infrastructure metrics. Considers all applicable preferences that you might have set at the resource, account,
        and organization level. When you create a recommendation preference, you can set its status to Active or
        Inactive. Use this action to view the recommendation preferences that are in effect, or Active.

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
            self._with_raw_response.get_effective_recommendation_preferences(
                x_amz_target, request_options=request_options
            ),
        )

    def get_enrollment_status(
        self, x_amz_target: XAmzTargetGetEnrollmentStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the enrollment (opt in) status of an account to the Compute Optimizer service. If the account is the
        management account of an organization, this action also confirms the enrollment status of member accounts of the
        organization. Use the GetEnrollmentStatusesForOrganization action to get detailed information about the
        enrollment status of member accounts of an organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_enrollment_status(x_amz_target, request_options=request_options))

    def get_enrollment_statuses_for_organization(
        self,
        x_amz_target: XAmzTargetGetEnrollmentStatusesForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the Compute Optimizer enrollment (opt-in) status of organization member accounts, if your account is
        an organization management account. To get the enrollment status of standalone accounts, use the
        GetEnrollmentStatus action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.get_enrollment_statuses_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    def get_lambda_function_recommendations(
        self,
        x_amz_target: XAmzTargetGetLambdaFunctionRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Lambda function recommendations. Compute Optimizer generates recommendations for functions that meet
        a specific set of requirements. For more information, see the Supported resources and requirements in the
        Compute Optimizer User Guide.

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
            self._with_raw_response.get_lambda_function_recommendations(x_amz_target, request_options=request_options)
        )

    def get_recommendation_preferences(
        self,
        x_amz_target: XAmzTargetGetRecommendationPreferencesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns existing recommendation preferences, such as enhanced infrastructure metrics. Use the scope parameter
        to specify which preferences to return. You can specify to return preferences for an organization, a specific
        account ID, or a specific EC2 instance or Auto Scaling group Amazon Resource Name (ARN). For more information,
        see Activating enhanced infrastructure metrics in the Compute Optimizer User Guide.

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
            self._with_raw_response.get_recommendation_preferences(x_amz_target, request_options=request_options)
        )

    def get_recommendation_summaries(
        self,
        x_amz_target: XAmzTargetGetRecommendationSummariesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the optimization findings for an account. It returns the number of: Amazon EC2 instances in an
        account that are Underprovisioned, Overprovisioned, or Optimized. EC2Auto Scaling groups in an account that are
        NotOptimized, or Optimized. Amazon EBS volumes in an account that are NotOptimized, or Optimized. Lambda
        functions in an account that are NotOptimized, or Optimized. Amazon ECS services in an account that are
        Underprovisioned, Overprovisioned, or Optimized. Commercial software licenses in an account that are
        InsufficientMetrics, NotOptimized or Optimized. Amazon Aurora and Amazon RDS databases in an account that are
        Underprovisioned, Overprovisioned, Optimized, or NotOptimized.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken; OptInRequiredException InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.get_recommendation_summaries(x_amz_target, request_options=request_options)
        )

    def put_recommendation_preferences(
        self,
        x_amz_target: XAmzTargetPutRecommendationPreferencesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new recommendation preference or updates an existing recommendation preference, such as enhanced
        infrastructure metrics. For more information, see Activating enhanced infrastructure metrics in the Compute
        Optimizer User Guide.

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
            self._with_raw_response.put_recommendation_preferences(x_amz_target, request_options=request_options)
        )

    def update_enrollment_status(
        self,
        x_amz_target: XAmzTargetUpdateEnrollmentStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the enrollment (opt in and opt out) status of an account to the Compute Optimizer service. If the
        account is a management account of an organization, this action can also be used to enroll member accounts of
        the organization. You must have the appropriate permissions to opt in to Compute Optimizer, to view its
        recommendations, and to opt out. For more information, see Controlling access with Amazon Web Services Identity
        and Access Management in the Compute Optimizer User Guide. When you opt in, Compute Optimizer automatically
        creates a service-linked role in your account to access its data. For more information, see Using Service-Linked
        Roles for Compute Optimizer in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_enrollment_status(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AwsComputeOptimizerWithRawResponse:
        return self._with_raw_response


class AsyncAwsComputeOptimizer:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAwsComputeOptimizerWithRawResponse(client, server, auth)

    async def delete_recommendation_preferences(
        self,
        x_amz_target: XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a recommendation preference, such as enhanced infrastructure metrics. For more information, see
        Activating enhanced infrastructure metrics in the Compute Optimizer User Guide.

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
            await self._with_raw_response.delete_recommendation_preferences(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_recommendation_export_jobs(
        self,
        x_amz_target: XAmzTargetDescribeRecommendationExportJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes recommendation export jobs created in the last seven days. Use the
        ExportAutoScalingGroupRecommendations or ExportEC2InstanceRecommendations actions to request an export of your
        recommendations. Then use the DescribeRecommendationExportJobs action to view your export jobs.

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
            await self._with_raw_response.describe_recommendation_export_jobs(
                x_amz_target, request_options=request_options
            ),
        )

    async def export_auto_scaling_group_recommendations(
        self,
        x_amz_target: XAmzTargetExportAutoScalingGroupRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Exports optimization recommendations for Auto Scaling groups. Recommendations are exported in a
        comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an
        existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting
        Recommendations in the Compute Optimizer User Guide. You can have only one Auto Scaling group export job in
        progress per Amazon Web Services Region.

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
            await self._with_raw_response.export_auto_scaling_group_recommendations(
                x_amz_target, request_options=request_options
            ),
        )

    async def export_ebs_volume_recommendations(
        self,
        x_amz_target: XAmzTargetExportEbsVolumeRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Exports optimization recommendations for Amazon EBS volumes. Recommendations are exported in a
        comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an
        existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting
        Recommendations in the Compute Optimizer User Guide. You can have only one Amazon EBS volume export job in
        progress per Amazon Web Services Region.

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
            await self._with_raw_response.export_ebs_volume_recommendations(
                x_amz_target, request_options=request_options
            ),
        )

    async def export_ec2_instance_recommendations(
        self,
        x_amz_target: XAmzTargetExportEc2InstanceRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Exports optimization recommendations for Amazon EC2 instances. Recommendations are exported in a
        comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an
        existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting
        Recommendations in the Compute Optimizer User Guide. You can have only one Amazon EC2 instance export job in
        progress per Amazon Web Services Region.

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
            await self._with_raw_response.export_ec2_instance_recommendations(
                x_amz_target, request_options=request_options
            ),
        )

    async def export_ecs_service_recommendations(
        self,
        x_amz_target: XAmzTargetExportEcsServiceRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Exports optimization recommendations for Amazon ECS services on Fargate. Recommendations are exported in a
        CSV file, and its metadata in a JSON file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that
        you specify. For more information, see Exporting Recommendations in the Compute Optimizer User Guide. You can
        only have one Amazon ECS service export job in progress per Amazon Web Services Region.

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
            await self._with_raw_response.export_ecs_service_recommendations(
                x_amz_target, request_options=request_options
            ),
        )

    async def export_lambda_function_recommendations(
        self,
        x_amz_target: XAmzTargetExportLambdaFunctionRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Exports optimization recommendations for Lambda functions. Recommendations are exported in a comma-separated
        values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an existing Amazon
        Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting Recommendations
        in the Compute Optimizer User Guide. You can have only one Lambda function export job in progress per Amazon Web
        Services Region.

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
            await self._with_raw_response.export_lambda_function_recommendations(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_auto_scaling_group_recommendations(
        self,
        x_amz_target: XAmzTargetGetAutoScalingGroupRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Auto Scaling group recommendations. Compute Optimizer generates recommendations for Amazon EC2 Auto
        Scaling groups that meet a specific set of requirements. For more information, see the Supported resources and
        requirements in the Compute Optimizer User Guide.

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
            await self._with_raw_response.get_auto_scaling_group_recommendations(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_ebs_volume_recommendations(
        self,
        x_amz_target: XAmzTargetGetEbsVolumeRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Amazon Elastic Block Store (Amazon EBS) volume recommendations. Compute Optimizer generates
        recommendations for Amazon EBS volumes that meet a specific set of requirements. For more information, see the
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
            await self._with_raw_response.get_ebs_volume_recommendations(x_amz_target, request_options=request_options)
        )

    async def get_ec2_instance_recommendations(
        self,
        x_amz_target: XAmzTargetGetEc2InstanceRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Amazon EC2 instance recommendations. Compute Optimizer generates recommendations for Amazon Elastic
        Compute Cloud (Amazon EC2) instances that meet a specific set of requirements. For more information, see the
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
            await self._with_raw_response.get_ec2_instance_recommendations(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_ec2_recommendation_projected_metrics(
        self,
        x_amz_target: XAmzTargetGetEc2RecommendationProjectedMetricsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the projected utilization metrics of Amazon EC2 instance recommendations. The Cpu and Memory metrics
        are the only projected utilization metrics returned when you run this action. Additionally, the Memory metric is
        returned only for resources that have the unified CloudWatch agent installed on them. For more information, see
        Enabling Memory Utilization with the CloudWatch Agent.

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
            await self._with_raw_response.get_ec2_recommendation_projected_metrics(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_ecs_service_recommendation_projected_metrics(
        self,
        x_amz_target: XAmzTargetGetEcsServiceRecommendationProjectedMetricsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the projected metrics of Amazon ECS service recommendations.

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
            await self._with_raw_response.get_ecs_service_recommendation_projected_metrics(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_ecs_service_recommendations(
        self,
        x_amz_target: XAmzTargetGetEcsServiceRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Amazon ECS service recommendations. Compute Optimizer generates recommendations for Amazon ECS
        services on Fargate that meet a specific set of requirements. For more information, see the Supported resources
        and requirements in the Compute Optimizer User Guide.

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
            await self._with_raw_response.get_ecs_service_recommendations(x_amz_target, request_options=request_options)
        )

    async def get_effective_recommendation_preferences(
        self,
        x_amz_target: XAmzTargetGetEffectiveRecommendationPreferencesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the recommendation preferences that are in effect for a given resource, such as enhanced
        infrastructure metrics. Considers all applicable preferences that you might have set at the resource, account,
        and organization level. When you create a recommendation preference, you can set its status to Active or
        Inactive. Use this action to view the recommendation preferences that are in effect, or Active.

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
            await self._with_raw_response.get_effective_recommendation_preferences(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_enrollment_status(
        self,
        x_amz_target: XAmzTargetGetEnrollmentStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the enrollment (opt in) status of an account to the Compute Optimizer service. If the account is the
        management account of an organization, this action also confirms the enrollment status of member accounts of the
        organization. Use the GetEnrollmentStatusesForOrganization action to get detailed information about the
        enrollment status of member accounts of an organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_enrollment_status(x_amz_target, request_options=request_options)
        )

    async def get_enrollment_statuses_for_organization(
        self,
        x_amz_target: XAmzTargetGetEnrollmentStatusesForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the Compute Optimizer enrollment (opt-in) status of organization member accounts, if your account is
        an organization management account. To get the enrollment status of standalone accounts, use the
        GetEnrollmentStatus action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_enrollment_statuses_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_lambda_function_recommendations(
        self,
        x_amz_target: XAmzTargetGetLambdaFunctionRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Lambda function recommendations. Compute Optimizer generates recommendations for functions that meet
        a specific set of requirements. For more information, see the Supported resources and requirements in the
        Compute Optimizer User Guide.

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
            await self._with_raw_response.get_lambda_function_recommendations(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_recommendation_preferences(
        self,
        x_amz_target: XAmzTargetGetRecommendationPreferencesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns existing recommendation preferences, such as enhanced infrastructure metrics. Use the scope parameter
        to specify which preferences to return. You can specify to return preferences for an organization, a specific
        account ID, or a specific EC2 instance or Auto Scaling group Amazon Resource Name (ARN). For more information,
        see Activating enhanced infrastructure metrics in the Compute Optimizer User Guide.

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
            await self._with_raw_response.get_recommendation_preferences(x_amz_target, request_options=request_options)
        )

    async def get_recommendation_summaries(
        self,
        x_amz_target: XAmzTargetGetRecommendationSummariesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the optimization findings for an account. It returns the number of: Amazon EC2 instances in an
        account that are Underprovisioned, Overprovisioned, or Optimized. EC2Auto Scaling groups in an account that are
        NotOptimized, or Optimized. Amazon EBS volumes in an account that are NotOptimized, or Optimized. Lambda
        functions in an account that are NotOptimized, or Optimized. Amazon ECS services in an account that are
        Underprovisioned, Overprovisioned, or Optimized. Commercial software licenses in an account that are
        InsufficientMetrics, NotOptimized or Optimized. Amazon Aurora and Amazon RDS databases in an account that are
        Underprovisioned, Overprovisioned, Optimized, or NotOptimized.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken; OptInRequiredException InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_recommendation_summaries(x_amz_target, request_options=request_options)
        )

    async def put_recommendation_preferences(
        self,
        x_amz_target: XAmzTargetPutRecommendationPreferencesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new recommendation preference or updates an existing recommendation preference, such as enhanced
        infrastructure metrics. For more information, see Activating enhanced infrastructure metrics in the Compute
        Optimizer User Guide.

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
            await self._with_raw_response.put_recommendation_preferences(x_amz_target, request_options=request_options)
        )

    async def update_enrollment_status(
        self,
        x_amz_target: XAmzTargetUpdateEnrollmentStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the enrollment (opt in and opt out) status of an account to the Compute Optimizer service. If the
        account is a management account of an organization, this action can also be used to enroll member accounts of
        the organization. You must have the appropriate permissions to opt in to Compute Optimizer, to view its
        recommendations, and to opt out. For more information, see Controlling access with Amazon Web Services Identity
        and Access Management in the Compute Optimizer User Guide. When you opt in, Compute Optimizer automatically
        creates a service-linked role in your account to access its data. For more information, see Using Service-Linked
        Roles for Compute Optimizer in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; MissingAuthenticationToken InternalServerException
                InvalidParameterValueException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_enrollment_status(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAwsComputeOptimizerWithRawResponse:
        return self._with_raw_response


class AwsComputeOptimizerWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_recommendation_preferences(
        self,
        x_amz_target: XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRecommendationPreferencesErrorBody]:
        """Deletes a recommendation preference, such as enhanced infrastructure metrics. For more information, see
        Activating enhanced infrastructure metrics in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#DeleteRecommendationPreferences"
            ),
            headers=[
                param[XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_recommendation_preferences_error_mapper,
            request_options=request_options,
        )

    def describe_recommendation_export_jobs(
        self,
        x_amz_target: XAmzTargetDescribeRecommendationExportJobsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRecommendationExportJobsErrorBody]:
        """Describes recommendation export jobs created in the last seven days. Use the
        ExportAutoScalingGroupRecommendations or ExportEC2InstanceRecommendations actions to request an export of your
        recommendations. Then use the DescribeRecommendationExportJobs action to view your export jobs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#DescribeRecommendationExportJobs"
            ),
            headers=[
                param[XAmzTargetDescribeRecommendationExportJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_recommendation_export_jobs_error_mapper,
            request_options=request_options,
        )

    def export_auto_scaling_group_recommendations(
        self,
        x_amz_target: XAmzTargetExportAutoScalingGroupRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportAutoScalingGroupRecommendationsErrorBody]:
        """Exports optimization recommendations for Auto Scaling groups. Recommendations are exported in a
        comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an
        existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting
        Recommendations in the Compute Optimizer User Guide. You can have only one Auto Scaling group export job in
        progress per Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#ExportAutoScalingGroupRecommendations"
            ),
            headers=[
                param[XAmzTargetExportAutoScalingGroupRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=export_auto_scaling_group_recommendations_error_mapper,
            request_options=request_options,
        )

    def export_ebs_volume_recommendations(
        self,
        x_amz_target: XAmzTargetExportEbsVolumeRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportEbsVolumeRecommendationsErrorBody]:
        """Exports optimization recommendations for Amazon EBS volumes. Recommendations are exported in a
        comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an
        existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting
        Recommendations in the Compute Optimizer User Guide. You can have only one Amazon EBS volume export job in
        progress per Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#ExportEBSVolumeRecommendations"
            ),
            headers=[
                param[XAmzTargetExportEbsVolumeRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=export_ebs_volume_recommendations_error_mapper,
            request_options=request_options,
        )

    def export_ec2_instance_recommendations(
        self,
        x_amz_target: XAmzTargetExportEc2InstanceRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportEc2InstanceRecommendationsErrorBody]:
        """Exports optimization recommendations for Amazon EC2 instances. Recommendations are exported in a
        comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an
        existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting
        Recommendations in the Compute Optimizer User Guide. You can have only one Amazon EC2 instance export job in
        progress per Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#ExportEC2InstanceRecommendations"
            ),
            headers=[
                param[XAmzTargetExportEc2InstanceRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=export_ec2_instance_recommendations_error_mapper,
            request_options=request_options,
        )

    def export_ecs_service_recommendations(
        self,
        x_amz_target: XAmzTargetExportEcsServiceRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportEcsServiceRecommendationsErrorBody]:
        """Exports optimization recommendations for Amazon ECS services on Fargate. Recommendations are exported in a
        CSV file, and its metadata in a JSON file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that
        you specify. For more information, see Exporting Recommendations in the Compute Optimizer User Guide. You can
        only have one Amazon ECS service export job in progress per Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#ExportECSServiceRecommendations"
            ),
            headers=[
                param[XAmzTargetExportEcsServiceRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=export_ecs_service_recommendations_error_mapper,
            request_options=request_options,
        )

    def export_lambda_function_recommendations(
        self,
        x_amz_target: XAmzTargetExportLambdaFunctionRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportLambdaFunctionRecommendationsErrorBody]:
        """Exports optimization recommendations for Lambda functions. Recommendations are exported in a comma-separated
        values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an existing Amazon
        Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting Recommendations
        in the Compute Optimizer User Guide. You can have only one Lambda function export job in progress per Amazon Web
        Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#ExportLambdaFunctionRecommendations"
            ),
            headers=[
                param[XAmzTargetExportLambdaFunctionRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=export_lambda_function_recommendations_error_mapper,
            request_options=request_options,
        )

    def get_auto_scaling_group_recommendations(
        self,
        x_amz_target: XAmzTargetGetAutoScalingGroupRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAutoScalingGroupRecommendationsErrorBody]:
        """Returns Auto Scaling group recommendations. Compute Optimizer generates recommendations for Amazon EC2 Auto
        Scaling groups that meet a specific set of requirements. For more information, see the Supported resources and
        requirements in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetAutoScalingGroupRecommendations"
            ),
            headers=[
                param[XAmzTargetGetAutoScalingGroupRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_auto_scaling_group_recommendations_error_mapper,
            request_options=request_options,
        )

    def get_ebs_volume_recommendations(
        self,
        x_amz_target: XAmzTargetGetEbsVolumeRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEbsVolumeRecommendationsErrorBody]:
        """Returns Amazon Elastic Block Store (Amazon EBS) volume recommendations. Compute Optimizer generates
        recommendations for Amazon EBS volumes that meet a specific set of requirements. For more information, see the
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
                "/#GetEBSVolumeRecommendations"
            ),
            headers=[
                param[XAmzTargetGetEbsVolumeRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_ebs_volume_recommendations_error_mapper,
            request_options=request_options,
        )

    def get_ec2_instance_recommendations(
        self,
        x_amz_target: XAmzTargetGetEc2InstanceRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEc2InstanceRecommendationsErrorBody]:
        """Returns Amazon EC2 instance recommendations. Compute Optimizer generates recommendations for Amazon Elastic
        Compute Cloud (Amazon EC2) instances that meet a specific set of requirements. For more information, see the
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
                "/#GetEC2InstanceRecommendations"
            ),
            headers=[
                param[XAmzTargetGetEc2InstanceRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_ec2_instance_recommendations_error_mapper,
            request_options=request_options,
        )

    def get_ec2_recommendation_projected_metrics(
        self,
        x_amz_target: XAmzTargetGetEc2RecommendationProjectedMetricsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEc2RecommendationProjectedMetricsErrorBody]:
        """Returns the projected utilization metrics of Amazon EC2 instance recommendations. The Cpu and Memory metrics
        are the only projected utilization metrics returned when you run this action. Additionally, the Memory metric is
        returned only for resources that have the unified CloudWatch agent installed on them. For more information, see
        Enabling Memory Utilization with the CloudWatch Agent.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetEC2RecommendationProjectedMetrics"
            ),
            headers=[
                param[XAmzTargetGetEc2RecommendationProjectedMetricsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_ec2_recommendation_projected_metrics_error_mapper,
            request_options=request_options,
        )

    def get_ecs_service_recommendation_projected_metrics(
        self,
        x_amz_target: XAmzTargetGetEcsServiceRecommendationProjectedMetricsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEcsServiceRecommendationProjectedMetricsErrorBody]:
        """Returns the projected metrics of Amazon ECS service recommendations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetECSServiceRecommendationProjectedMetrics"
            ),
            headers=[
                param[XAmzTargetGetEcsServiceRecommendationProjectedMetricsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_ecs_service_recommendation_projected_metrics_error_mapper,
            request_options=request_options,
        )

    def get_ecs_service_recommendations(
        self,
        x_amz_target: XAmzTargetGetEcsServiceRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEcsServiceRecommendationsErrorBody]:
        """Returns Amazon ECS service recommendations. Compute Optimizer generates recommendations for Amazon ECS
        services on Fargate that meet a specific set of requirements. For more information, see the Supported resources
        and requirements in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetECSServiceRecommendations"
            ),
            headers=[
                param[XAmzTargetGetEcsServiceRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_ecs_service_recommendations_error_mapper,
            request_options=request_options,
        )

    def get_effective_recommendation_preferences(
        self,
        x_amz_target: XAmzTargetGetEffectiveRecommendationPreferencesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEffectiveRecommendationPreferencesErrorBody]:
        """Returns the recommendation preferences that are in effect for a given resource, such as enhanced
        infrastructure metrics. Considers all applicable preferences that you might have set at the resource, account,
        and organization level. When you create a recommendation preference, you can set its status to Active or
        Inactive. Use this action to view the recommendation preferences that are in effect, or Active.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetEffectiveRecommendationPreferences"
            ),
            headers=[
                param[XAmzTargetGetEffectiveRecommendationPreferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_effective_recommendation_preferences_error_mapper,
            request_options=request_options,
        )

    def get_enrollment_status(
        self, x_amz_target: XAmzTargetGetEnrollmentStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetEnrollmentStatusErrorBody]:
        """Returns the enrollment (opt in) status of an account to the Compute Optimizer service. If the account is the
        management account of an organization, this action also confirms the enrollment status of member accounts of the
        organization. Use the GetEnrollmentStatusesForOrganization action to get detailed information about the
        enrollment status of member accounts of an organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api("/#GetEnrollmentStatus"),
            headers=[
                param[XAmzTargetGetEnrollmentStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_enrollment_status_error_mapper,
            request_options=request_options,
        )

    def get_enrollment_statuses_for_organization(
        self,
        x_amz_target: XAmzTargetGetEnrollmentStatusesForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEnrollmentStatusesForOrganizationErrorBody]:
        """Returns the Compute Optimizer enrollment (opt-in) status of organization member accounts, if your account is
        an organization management account. To get the enrollment status of standalone accounts, use the
        GetEnrollmentStatus action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetEnrollmentStatusesForOrganization"
            ),
            headers=[
                param[XAmzTargetGetEnrollmentStatusesForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_enrollment_statuses_for_organization_error_mapper,
            request_options=request_options,
        )

    def get_lambda_function_recommendations(
        self,
        x_amz_target: XAmzTargetGetLambdaFunctionRecommendationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLambdaFunctionRecommendationsErrorBody]:
        """Returns Lambda function recommendations. Compute Optimizer generates recommendations for functions that meet
        a specific set of requirements. For more information, see the Supported resources and requirements in the
        Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetLambdaFunctionRecommendations"
            ),
            headers=[
                param[XAmzTargetGetLambdaFunctionRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_lambda_function_recommendations_error_mapper,
            request_options=request_options,
        )

    def get_recommendation_preferences(
        self,
        x_amz_target: XAmzTargetGetRecommendationPreferencesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRecommendationPreferencesErrorBody]:
        """Returns existing recommendation preferences, such as enhanced infrastructure metrics. Use the scope parameter
        to specify which preferences to return. You can specify to return preferences for an organization, a specific
        account ID, or a specific EC2 instance or Auto Scaling group Amazon Resource Name (ARN). For more information,
        see Activating enhanced infrastructure metrics in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetRecommendationPreferences"
            ),
            headers=[
                param[XAmzTargetGetRecommendationPreferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_recommendation_preferences_error_mapper,
            request_options=request_options,
        )

    def get_recommendation_summaries(
        self,
        x_amz_target: XAmzTargetGetRecommendationSummariesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRecommendationSummariesErrorBody]:
        """Returns the optimization findings for an account. It returns the number of: Amazon EC2 instances in an
        account that are Underprovisioned, Overprovisioned, or Optimized. EC2Auto Scaling groups in an account that are
        NotOptimized, or Optimized. Amazon EBS volumes in an account that are NotOptimized, or Optimized. Lambda
        functions in an account that are NotOptimized, or Optimized. Amazon ECS services in an account that are
        Underprovisioned, Overprovisioned, or Optimized. Commercial software licenses in an account that are
        InsufficientMetrics, NotOptimized or Optimized. Amazon Aurora and Amazon RDS databases in an account that are
        Underprovisioned, Overprovisioned, Optimized, or NotOptimized.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetRecommendationSummaries"
            ),
            headers=[
                param[XAmzTargetGetRecommendationSummariesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_recommendation_summaries_error_mapper,
            request_options=request_options,
        )

    def put_recommendation_preferences(
        self,
        x_amz_target: XAmzTargetPutRecommendationPreferencesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRecommendationPreferencesErrorBody]:
        """Creates a new recommendation preference or updates an existing recommendation preference, such as enhanced
        infrastructure metrics. For more information, see Activating enhanced infrastructure metrics in the Compute
        Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#PutRecommendationPreferences"
            ),
            headers=[
                param[XAmzTargetPutRecommendationPreferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_recommendation_preferences_error_mapper,
            request_options=request_options,
        )

    def update_enrollment_status(
        self,
        x_amz_target: XAmzTargetUpdateEnrollmentStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateEnrollmentStatusErrorBody]:
        """Updates the enrollment (opt in and opt out) status of an account to the Compute Optimizer service. If the
        account is a management account of an organization, this action can also be used to enroll member accounts of
        the organization. You must have the appropriate permissions to opt in to Compute Optimizer, to view its
        recommendations, and to opt out. For more information, see Controlling access with Amazon Web Services Identity
        and Access Management in the Compute Optimizer User Guide. When you opt in, Compute Optimizer automatically
        creates a service-linked role in your account to access its data. For more information, see Using Service-Linked
        Roles for Compute Optimizer in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#UpdateEnrollmentStatus"
            ),
            headers=[
                param[XAmzTargetUpdateEnrollmentStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_enrollment_status_error_mapper,
            request_options=request_options,
        )


class AsyncAwsComputeOptimizerWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_recommendation_preferences(
        self,
        x_amz_target: XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRecommendationPreferencesErrorBody]:
        """Deletes a recommendation preference, such as enhanced infrastructure metrics. For more information, see
        Activating enhanced infrastructure metrics in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#DeleteRecommendationPreferences"
            ),
            headers=[
                param[XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_recommendation_preferences_error_mapper,
            request_options=request_options,
        )

    async def describe_recommendation_export_jobs(
        self,
        x_amz_target: XAmzTargetDescribeRecommendationExportJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRecommendationExportJobsErrorBody]:
        """Describes recommendation export jobs created in the last seven days. Use the
        ExportAutoScalingGroupRecommendations or ExportEC2InstanceRecommendations actions to request an export of your
        recommendations. Then use the DescribeRecommendationExportJobs action to view your export jobs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#DescribeRecommendationExportJobs"
            ),
            headers=[
                param[XAmzTargetDescribeRecommendationExportJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_recommendation_export_jobs_error_mapper,
            request_options=request_options,
        )

    async def export_auto_scaling_group_recommendations(
        self,
        x_amz_target: XAmzTargetExportAutoScalingGroupRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportAutoScalingGroupRecommendationsErrorBody]:
        """Exports optimization recommendations for Auto Scaling groups. Recommendations are exported in a
        comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an
        existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting
        Recommendations in the Compute Optimizer User Guide. You can have only one Auto Scaling group export job in
        progress per Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#ExportAutoScalingGroupRecommendations"
            ),
            headers=[
                param[XAmzTargetExportAutoScalingGroupRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=export_auto_scaling_group_recommendations_error_mapper,
            request_options=request_options,
        )

    async def export_ebs_volume_recommendations(
        self,
        x_amz_target: XAmzTargetExportEbsVolumeRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportEbsVolumeRecommendationsErrorBody]:
        """Exports optimization recommendations for Amazon EBS volumes. Recommendations are exported in a
        comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an
        existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting
        Recommendations in the Compute Optimizer User Guide. You can have only one Amazon EBS volume export job in
        progress per Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#ExportEBSVolumeRecommendations"
            ),
            headers=[
                param[XAmzTargetExportEbsVolumeRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=export_ebs_volume_recommendations_error_mapper,
            request_options=request_options,
        )

    async def export_ec2_instance_recommendations(
        self,
        x_amz_target: XAmzTargetExportEc2InstanceRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportEc2InstanceRecommendationsErrorBody]:
        """Exports optimization recommendations for Amazon EC2 instances. Recommendations are exported in a
        comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an
        existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting
        Recommendations in the Compute Optimizer User Guide. You can have only one Amazon EC2 instance export job in
        progress per Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#ExportEC2InstanceRecommendations"
            ),
            headers=[
                param[XAmzTargetExportEc2InstanceRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=export_ec2_instance_recommendations_error_mapper,
            request_options=request_options,
        )

    async def export_ecs_service_recommendations(
        self,
        x_amz_target: XAmzTargetExportEcsServiceRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportEcsServiceRecommendationsErrorBody]:
        """Exports optimization recommendations for Amazon ECS services on Fargate. Recommendations are exported in a
        CSV file, and its metadata in a JSON file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that
        you specify. For more information, see Exporting Recommendations in the Compute Optimizer User Guide. You can
        only have one Amazon ECS service export job in progress per Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#ExportECSServiceRecommendations"
            ),
            headers=[
                param[XAmzTargetExportEcsServiceRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=export_ecs_service_recommendations_error_mapper,
            request_options=request_options,
        )

    async def export_lambda_function_recommendations(
        self,
        x_amz_target: XAmzTargetExportLambdaFunctionRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportLambdaFunctionRecommendationsErrorBody]:
        """Exports optimization recommendations for Lambda functions. Recommendations are exported in a comma-separated
        values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an existing Amazon
        Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting Recommendations
        in the Compute Optimizer User Guide. You can have only one Lambda function export job in progress per Amazon Web
        Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#ExportLambdaFunctionRecommendations"
            ),
            headers=[
                param[XAmzTargetExportLambdaFunctionRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=export_lambda_function_recommendations_error_mapper,
            request_options=request_options,
        )

    async def get_auto_scaling_group_recommendations(
        self,
        x_amz_target: XAmzTargetGetAutoScalingGroupRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAutoScalingGroupRecommendationsErrorBody]:
        """Returns Auto Scaling group recommendations. Compute Optimizer generates recommendations for Amazon EC2 Auto
        Scaling groups that meet a specific set of requirements. For more information, see the Supported resources and
        requirements in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetAutoScalingGroupRecommendations"
            ),
            headers=[
                param[XAmzTargetGetAutoScalingGroupRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_auto_scaling_group_recommendations_error_mapper,
            request_options=request_options,
        )

    async def get_ebs_volume_recommendations(
        self,
        x_amz_target: XAmzTargetGetEbsVolumeRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEbsVolumeRecommendationsErrorBody]:
        """Returns Amazon Elastic Block Store (Amazon EBS) volume recommendations. Compute Optimizer generates
        recommendations for Amazon EBS volumes that meet a specific set of requirements. For more information, see the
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
                "/#GetEBSVolumeRecommendations"
            ),
            headers=[
                param[XAmzTargetGetEbsVolumeRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_ebs_volume_recommendations_error_mapper,
            request_options=request_options,
        )

    async def get_ec2_instance_recommendations(
        self,
        x_amz_target: XAmzTargetGetEc2InstanceRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEc2InstanceRecommendationsErrorBody]:
        """Returns Amazon EC2 instance recommendations. Compute Optimizer generates recommendations for Amazon Elastic
        Compute Cloud (Amazon EC2) instances that meet a specific set of requirements. For more information, see the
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
                "/#GetEC2InstanceRecommendations"
            ),
            headers=[
                param[XAmzTargetGetEc2InstanceRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_ec2_instance_recommendations_error_mapper,
            request_options=request_options,
        )

    async def get_ec2_recommendation_projected_metrics(
        self,
        x_amz_target: XAmzTargetGetEc2RecommendationProjectedMetricsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEc2RecommendationProjectedMetricsErrorBody]:
        """Returns the projected utilization metrics of Amazon EC2 instance recommendations. The Cpu and Memory metrics
        are the only projected utilization metrics returned when you run this action. Additionally, the Memory metric is
        returned only for resources that have the unified CloudWatch agent installed on them. For more information, see
        Enabling Memory Utilization with the CloudWatch Agent.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetEC2RecommendationProjectedMetrics"
            ),
            headers=[
                param[XAmzTargetGetEc2RecommendationProjectedMetricsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_ec2_recommendation_projected_metrics_error_mapper,
            request_options=request_options,
        )

    async def get_ecs_service_recommendation_projected_metrics(
        self,
        x_amz_target: XAmzTargetGetEcsServiceRecommendationProjectedMetricsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEcsServiceRecommendationProjectedMetricsErrorBody]:
        """Returns the projected metrics of Amazon ECS service recommendations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetECSServiceRecommendationProjectedMetrics"
            ),
            headers=[
                param[XAmzTargetGetEcsServiceRecommendationProjectedMetricsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_ecs_service_recommendation_projected_metrics_error_mapper,
            request_options=request_options,
        )

    async def get_ecs_service_recommendations(
        self,
        x_amz_target: XAmzTargetGetEcsServiceRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEcsServiceRecommendationsErrorBody]:
        """Returns Amazon ECS service recommendations. Compute Optimizer generates recommendations for Amazon ECS
        services on Fargate that meet a specific set of requirements. For more information, see the Supported resources
        and requirements in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetECSServiceRecommendations"
            ),
            headers=[
                param[XAmzTargetGetEcsServiceRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_ecs_service_recommendations_error_mapper,
            request_options=request_options,
        )

    async def get_effective_recommendation_preferences(
        self,
        x_amz_target: XAmzTargetGetEffectiveRecommendationPreferencesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEffectiveRecommendationPreferencesErrorBody]:
        """Returns the recommendation preferences that are in effect for a given resource, such as enhanced
        infrastructure metrics. Considers all applicable preferences that you might have set at the resource, account,
        and organization level. When you create a recommendation preference, you can set its status to Active or
        Inactive. Use this action to view the recommendation preferences that are in effect, or Active.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetEffectiveRecommendationPreferences"
            ),
            headers=[
                param[XAmzTargetGetEffectiveRecommendationPreferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_effective_recommendation_preferences_error_mapper,
            request_options=request_options,
        )

    async def get_enrollment_status(
        self,
        x_amz_target: XAmzTargetGetEnrollmentStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEnrollmentStatusErrorBody]:
        """Returns the enrollment (opt in) status of an account to the Compute Optimizer service. If the account is the
        management account of an organization, this action also confirms the enrollment status of member accounts of the
        organization. Use the GetEnrollmentStatusesForOrganization action to get detailed information about the
        enrollment status of member accounts of an organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api("/#GetEnrollmentStatus"),
            headers=[
                param[XAmzTargetGetEnrollmentStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_enrollment_status_error_mapper,
            request_options=request_options,
        )

    async def get_enrollment_statuses_for_organization(
        self,
        x_amz_target: XAmzTargetGetEnrollmentStatusesForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEnrollmentStatusesForOrganizationErrorBody]:
        """Returns the Compute Optimizer enrollment (opt-in) status of organization member accounts, if your account is
        an organization management account. To get the enrollment status of standalone accounts, use the
        GetEnrollmentStatus action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetEnrollmentStatusesForOrganization"
            ),
            headers=[
                param[XAmzTargetGetEnrollmentStatusesForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_enrollment_statuses_for_organization_error_mapper,
            request_options=request_options,
        )

    async def get_lambda_function_recommendations(
        self,
        x_amz_target: XAmzTargetGetLambdaFunctionRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLambdaFunctionRecommendationsErrorBody]:
        """Returns Lambda function recommendations. Compute Optimizer generates recommendations for functions that meet
        a specific set of requirements. For more information, see the Supported resources and requirements in the
        Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetLambdaFunctionRecommendations"
            ),
            headers=[
                param[XAmzTargetGetLambdaFunctionRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_lambda_function_recommendations_error_mapper,
            request_options=request_options,
        )

    async def get_recommendation_preferences(
        self,
        x_amz_target: XAmzTargetGetRecommendationPreferencesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRecommendationPreferencesErrorBody]:
        """Returns existing recommendation preferences, such as enhanced infrastructure metrics. Use the scope parameter
        to specify which preferences to return. You can specify to return preferences for an organization, a specific
        account ID, or a specific EC2 instance or Auto Scaling group Amazon Resource Name (ARN). For more information,
        see Activating enhanced infrastructure metrics in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetRecommendationPreferences"
            ),
            headers=[
                param[XAmzTargetGetRecommendationPreferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_recommendation_preferences_error_mapper,
            request_options=request_options,
        )

    async def get_recommendation_summaries(
        self,
        x_amz_target: XAmzTargetGetRecommendationSummariesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRecommendationSummariesErrorBody]:
        """Returns the optimization findings for an account. It returns the number of: Amazon EC2 instances in an
        account that are Underprovisioned, Overprovisioned, or Optimized. EC2Auto Scaling groups in an account that are
        NotOptimized, or Optimized. Amazon EBS volumes in an account that are NotOptimized, or Optimized. Lambda
        functions in an account that are NotOptimized, or Optimized. Amazon ECS services in an account that are
        Underprovisioned, Overprovisioned, or Optimized. Commercial software licenses in an account that are
        InsufficientMetrics, NotOptimized or Optimized. Amazon Aurora and Amazon RDS databases in an account that are
        Underprovisioned, Overprovisioned, Optimized, or NotOptimized.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#GetRecommendationSummaries"
            ),
            headers=[
                param[XAmzTargetGetRecommendationSummariesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_recommendation_summaries_error_mapper,
            request_options=request_options,
        )

    async def put_recommendation_preferences(
        self,
        x_amz_target: XAmzTargetPutRecommendationPreferencesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRecommendationPreferencesErrorBody]:
        """Creates a new recommendation preference or updates an existing recommendation preference, such as enhanced
        infrastructure metrics. For more information, see Activating enhanced infrastructure metrics in the Compute
        Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#PutRecommendationPreferences"
            ),
            headers=[
                param[XAmzTargetPutRecommendationPreferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_recommendation_preferences_error_mapper,
            request_options=request_options,
        )

    async def update_enrollment_status(
        self,
        x_amz_target: XAmzTargetUpdateEnrollmentStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateEnrollmentStatusErrorBody]:
        """Updates the enrollment (opt in and opt out) status of an account to the Compute Optimizer service. If the
        account is a management account of an organization, this action can also be used to enroll member accounts of
        the organization. You must have the appropriate permissions to opt in to Compute Optimizer, to view its
        recommendations, and to opt out. For more information, see Controlling access with Amazon Web Services Identity
        and Access Management in the Compute Optimizer User Guide. When you opt in, Compute Optimizer automatically
        creates a service-linked role in your account to access its data. For more information, see Using Service-Linked
        Roles for Compute Optimizer in the Compute Optimizer User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_compute_optimizer_aws_compute_optimizer_api(
                "/#UpdateEnrollmentStatus"
            ),
            headers=[
                param[XAmzTargetUpdateEnrollmentStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_enrollment_status_error_mapper,
            request_options=request_options,
        )
