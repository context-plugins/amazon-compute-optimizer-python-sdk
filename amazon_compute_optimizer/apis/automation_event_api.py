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
from ..errors.get_automation_event_error import GetAutomationEventErrorBody, get_automation_event_error_mapper
from ..errors.list_automation_events_error import ListAutomationEventsErrorBody, list_automation_events_error_mapper
from ..errors.start_automation_event_error import StartAutomationEventErrorBody, start_automation_event_error_mapper
from ..models.enums.x_amz_target_aws_compute_optimizer_automation_event_api import (
    XAmzTargetAwsComputeOptimizerAutomationEventApiOrStr,
)
from ..models.enums.x_amz_target_list_automation_events import XAmzTargetListAutomationEventsOrStr
from ..models.enums.x_amz_target_start_automation_event import XAmzTargetStartAutomationEventOrStr
from ..server.server import Server


class AutomationEventApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AutomationEventApiWithRawResponse(client, server, auth)

    def get_automation_event(
        self,
        x_amz_target: XAmzTargetAwsComputeOptimizerAutomationEventApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details about a specific automation event.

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
        return unwrap(self._with_raw_response.get_automation_event(x_amz_target, request_options=request_options))

    def list_automation_events(
        self, x_amz_target: XAmzTargetListAutomationEventsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists automation events based on specified filters. You can retrieve events that were created within the past
        year.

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
        return unwrap(self._with_raw_response.list_automation_events(x_amz_target, request_options=request_options))

    def start_automation_event(
        self, x_amz_target: XAmzTargetStartAutomationEventOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Initiates a one-time, on-demand automation for the specified recommended action. Management accounts and
        delegated administrators can only initiate recommended actions for associated member accounts. You can associate
        a member account using AssociateAccounts.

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
        return unwrap(self._with_raw_response.start_automation_event(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AutomationEventApiWithRawResponse:
        return self._with_raw_response


class AsyncAutomationEventApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAutomationEventApiWithRawResponse(client, server, auth)

    async def get_automation_event(
        self,
        x_amz_target: XAmzTargetAwsComputeOptimizerAutomationEventApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details about a specific automation event.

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
        return unwrap(await self._with_raw_response.get_automation_event(x_amz_target, request_options=request_options))

    async def list_automation_events(
        self,
        x_amz_target: XAmzTargetListAutomationEventsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists automation events based on specified filters. You can retrieve events that were created within the past
        year.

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
            await self._with_raw_response.list_automation_events(x_amz_target, request_options=request_options)
        )

    async def start_automation_event(
        self,
        x_amz_target: XAmzTargetStartAutomationEventOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Initiates a one-time, on-demand automation for the specified recommended action. Management accounts and
        delegated administrators can only initiate recommended actions for associated member accounts. You can associate
        a member account using AssociateAccounts.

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
            await self._with_raw_response.start_automation_event(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAutomationEventApiWithRawResponse:
        return self._with_raw_response


class AutomationEventApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_automation_event(
        self,
        x_amz_target: XAmzTargetAwsComputeOptimizerAutomationEventApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAutomationEventErrorBody]:
        """Retrieves details about a specific automation event.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAutomationEvent"),
            headers=[
                param[XAmzTargetAwsComputeOptimizerAutomationEventApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_automation_event_error_mapper,
            request_options=request_options,
        )

    def list_automation_events(
        self, x_amz_target: XAmzTargetListAutomationEventsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAutomationEventsErrorBody]:
        """Lists automation events based on specified filters. You can retrieve events that were created within the past
        year.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAutomationEvents"),
            headers=[
                param[XAmzTargetListAutomationEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_automation_events_error_mapper,
            request_options=request_options,
        )

    def start_automation_event(
        self, x_amz_target: XAmzTargetStartAutomationEventOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartAutomationEventErrorBody]:
        """Initiates a one-time, on-demand automation for the specified recommended action. Management accounts and
        delegated administrators can only initiate recommended actions for associated member accounts. You can associate
        a member account using AssociateAccounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartAutomationEvent"),
            headers=[
                param[XAmzTargetStartAutomationEventOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_automation_event_error_mapper,
            request_options=request_options,
        )


class AsyncAutomationEventApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_automation_event(
        self,
        x_amz_target: XAmzTargetAwsComputeOptimizerAutomationEventApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAutomationEventErrorBody]:
        """Retrieves details about a specific automation event.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAutomationEvent"),
            headers=[
                param[XAmzTargetAwsComputeOptimizerAutomationEventApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_automation_event_error_mapper,
            request_options=request_options,
        )

    async def list_automation_events(
        self,
        x_amz_target: XAmzTargetListAutomationEventsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAutomationEventsErrorBody]:
        """Lists automation events based on specified filters. You can retrieve events that were created within the past
        year.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAutomationEvents"),
            headers=[
                param[XAmzTargetListAutomationEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_automation_events_error_mapper,
            request_options=request_options,
        )

    async def start_automation_event(
        self,
        x_amz_target: XAmzTargetStartAutomationEventOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartAutomationEventErrorBody]:
        """Initiates a one-time, on-demand automation for the specified recommended action. Management accounts and
        delegated administrators can only initiate recommended actions for associated member accounts. You can associate
        a member account using AssociateAccounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartAutomationEvent"),
            headers=[
                param[XAmzTargetStartAutomationEventOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_automation_event_error_mapper,
            request_options=request_options,
        )
