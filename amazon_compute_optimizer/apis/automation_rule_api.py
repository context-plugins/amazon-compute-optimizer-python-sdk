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
from ..errors.create_automation_rule_error import CreateAutomationRuleErrorBody, create_automation_rule_error_mapper
from ..errors.delete_automation_rule_error import DeleteAutomationRuleErrorBody, delete_automation_rule_error_mapper
from ..errors.get_automation_rule_error import GetAutomationRuleErrorBody, get_automation_rule_error_mapper
from ..errors.list_automation_rules_error import ListAutomationRulesErrorBody, list_automation_rules_error_mapper
from ..errors.update_automation_rule_error import UpdateAutomationRuleErrorBody, update_automation_rule_error_mapper
from ..models.enums.x_amz_target_aws_compute_optimizer_automation_rule_api import (
    XAmzTargetAwsComputeOptimizerAutomationRuleApiOrStr,
)
from ..models.enums.x_amz_target_delete_automation_rule import XAmzTargetDeleteAutomationRuleOrStr
from ..models.enums.x_amz_target_get_automation_rule import XAmzTargetGetAutomationRuleOrStr
from ..models.enums.x_amz_target_list_automation_rules import XAmzTargetListAutomationRulesOrStr
from ..models.enums.x_amz_target_update_automation_rule import XAmzTargetUpdateAutomationRuleOrStr
from ..server.server import Server


class AutomationRuleApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AutomationRuleApiWithRawResponse(client, server, auth)

    def create_automation_rule(
        self,
        x_amz_target: XAmzTargetAwsComputeOptimizerAutomationRuleApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new automation rule to apply recommended actions to resources based on specified criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException IdempotencyTokenInUseException;
                IdempotentParameterMismatchException InternalServerException InvalidParameterValueException
                ResourceNotFoundException ServiceQuotaExceededException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_automation_rule(x_amz_target, request_options=request_options))

    def delete_automation_rule(
        self, x_amz_target: XAmzTargetDeleteAutomationRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an existing automation rule.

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
        return unwrap(self._with_raw_response.delete_automation_rule(x_amz_target, request_options=request_options))

    def get_automation_rule(
        self, x_amz_target: XAmzTargetGetAutomationRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details about a specific automation rule.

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
        return unwrap(self._with_raw_response.get_automation_rule(x_amz_target, request_options=request_options))

    def list_automation_rules(
        self, x_amz_target: XAmzTargetListAutomationRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the automation rules that match specified filters.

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
        return unwrap(self._with_raw_response.list_automation_rules(x_amz_target, request_options=request_options))

    def update_automation_rule(
        self, x_amz_target: XAmzTargetUpdateAutomationRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing automation rule.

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
        return unwrap(self._with_raw_response.update_automation_rule(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AutomationRuleApiWithRawResponse:
        return self._with_raw_response


class AsyncAutomationRuleApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAutomationRuleApiWithRawResponse(client, server, auth)

    async def create_automation_rule(
        self,
        x_amz_target: XAmzTargetAwsComputeOptimizerAutomationRuleApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new automation rule to apply recommended actions to resources based on specified criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException IdempotencyTokenInUseException;
                IdempotentParameterMismatchException InternalServerException InvalidParameterValueException
                ResourceNotFoundException ServiceQuotaExceededException ServiceUnavailableException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_automation_rule(x_amz_target, request_options=request_options)
        )

    async def delete_automation_rule(
        self,
        x_amz_target: XAmzTargetDeleteAutomationRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing automation rule.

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
            await self._with_raw_response.delete_automation_rule(x_amz_target, request_options=request_options)
        )

    async def get_automation_rule(
        self,
        x_amz_target: XAmzTargetGetAutomationRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details about a specific automation rule.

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
        return unwrap(await self._with_raw_response.get_automation_rule(x_amz_target, request_options=request_options))

    async def list_automation_rules(
        self,
        x_amz_target: XAmzTargetListAutomationRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the automation rules that match specified filters.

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
            await self._with_raw_response.list_automation_rules(x_amz_target, request_options=request_options)
        )

    async def update_automation_rule(
        self,
        x_amz_target: XAmzTargetUpdateAutomationRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing automation rule.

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
            await self._with_raw_response.update_automation_rule(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAutomationRuleApiWithRawResponse:
        return self._with_raw_response


class AutomationRuleApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_automation_rule(
        self,
        x_amz_target: XAmzTargetAwsComputeOptimizerAutomationRuleApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAutomationRuleErrorBody]:
        """Creates a new automation rule to apply recommended actions to resources based on specified criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAutomationRule"),
            headers=[
                param[XAmzTargetAwsComputeOptimizerAutomationRuleApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_automation_rule_error_mapper,
            request_options=request_options,
        )

    def delete_automation_rule(
        self, x_amz_target: XAmzTargetDeleteAutomationRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAutomationRuleErrorBody]:
        """Deletes an existing automation rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAutomationRule"),
            headers=[
                param[XAmzTargetDeleteAutomationRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_automation_rule_error_mapper,
            request_options=request_options,
        )

    def get_automation_rule(
        self, x_amz_target: XAmzTargetGetAutomationRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAutomationRuleErrorBody]:
        """Retrieves details about a specific automation rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAutomationRule"),
            headers=[
                param[XAmzTargetGetAutomationRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_automation_rule_error_mapper,
            request_options=request_options,
        )

    def list_automation_rules(
        self, x_amz_target: XAmzTargetListAutomationRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAutomationRulesErrorBody]:
        """Lists the automation rules that match specified filters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAutomationRules"),
            headers=[
                param[XAmzTargetListAutomationRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_automation_rules_error_mapper,
            request_options=request_options,
        )

    def update_automation_rule(
        self, x_amz_target: XAmzTargetUpdateAutomationRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateAutomationRuleErrorBody]:
        """Updates an existing automation rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAutomationRule"),
            headers=[
                param[XAmzTargetUpdateAutomationRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_automation_rule_error_mapper,
            request_options=request_options,
        )


class AsyncAutomationRuleApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_automation_rule(
        self,
        x_amz_target: XAmzTargetAwsComputeOptimizerAutomationRuleApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAutomationRuleErrorBody]:
        """Creates a new automation rule to apply recommended actions to resources based on specified criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAutomationRule"),
            headers=[
                param[XAmzTargetAwsComputeOptimizerAutomationRuleApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_automation_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_automation_rule(
        self,
        x_amz_target: XAmzTargetDeleteAutomationRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAutomationRuleErrorBody]:
        """Deletes an existing automation rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAutomationRule"),
            headers=[
                param[XAmzTargetDeleteAutomationRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_automation_rule_error_mapper,
            request_options=request_options,
        )

    async def get_automation_rule(
        self,
        x_amz_target: XAmzTargetGetAutomationRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAutomationRuleErrorBody]:
        """Retrieves details about a specific automation rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAutomationRule"),
            headers=[
                param[XAmzTargetGetAutomationRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_automation_rule_error_mapper,
            request_options=request_options,
        )

    async def list_automation_rules(
        self,
        x_amz_target: XAmzTargetListAutomationRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAutomationRulesErrorBody]:
        """Lists the automation rules that match specified filters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAutomationRules"),
            headers=[
                param[XAmzTargetListAutomationRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_automation_rules_error_mapper,
            request_options=request_options,
        )

    async def update_automation_rule(
        self,
        x_amz_target: XAmzTargetUpdateAutomationRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAutomationRuleErrorBody]:
        """Updates an existing automation rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAutomationRule"),
            headers=[
                param[XAmzTargetUpdateAutomationRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_automation_rule_error_mapper,
            request_options=request_options,
        )
