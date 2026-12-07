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
from ..errors.associate_accounts_error import AssociateAccountsErrorBody, associate_accounts_error_mapper
from ..errors.disassociate_accounts_error import DisassociateAccountsErrorBody, disassociate_accounts_error_mapper
from ..errors.list_accounts_error import ListAccountsErrorBody, list_accounts_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_disassociate_accounts import XAmzTargetDisassociateAccountsOrStr
from ..models.enums.x_amz_target_list_accounts import XAmzTargetListAccountsOrStr
from ..server.server import Server


class Account:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccountWithRawResponse(client, server, auth)

    def associate_accounts(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Associates one or more member accounts with your organization's management account, enabling centralized
        implementation of optimization actions across those accounts. Once associated, the management account (or a
        delegated administrator) can apply recommended actions to the member account. When you associate a member
        account, its organization rule mode is automatically set to "Any allowed," which permits the management account
        to create Automation rules that automatically apply actions to that account. If the member account has not
        previously enabled the Automation feature, the association process automatically enables it. Only the management
        account or a delegated administrator can perform this action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException IdempotencyTokenInUseException;
                IdempotentParameterMismatchException InternalServerException InvalidParameterValueException;
                NotManagementAccountException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.associate_accounts(x_amz_target, request_options=request_options))

    def disassociate_accounts(
        self, x_amz_target: XAmzTargetDisassociateAccountsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Disassociates member accounts from your organization's management account, removing centralized automation
        capabilities. Once disassociated, organization rules no longer apply to the member account, and the management
        account (or delegated administrator) cannot create Automation rules for that account. Only the management
        account or a delegated administrator can perform this action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException IdempotencyTokenInUseException;
                IdempotentParameterMismatchException InternalServerException InvalidParameterValueException;
                NotManagementAccountException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.disassociate_accounts(x_amz_target, request_options=request_options))

    def list_accounts(
        self, x_amz_target: XAmzTargetListAccountsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the accounts in your organization that are enrolled in Compute Optimizer and whether they have enabled
        Automation. Only the management account or a delegated administrator can perform this action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException; NotManagementAccountException ServiceUnavailableException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_accounts(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AccountWithRawResponse:
        return self._with_raw_response


class AsyncAccount:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccountWithRawResponse(client, server, auth)

    async def associate_accounts(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Associates one or more member accounts with your organization's management account, enabling centralized
        implementation of optimization actions across those accounts. Once associated, the management account (or a
        delegated administrator) can apply recommended actions to the member account. When you associate a member
        account, its organization rule mode is automatically set to "Any allowed," which permits the management account
        to create Automation rules that automatically apply actions to that account. If the member account has not
        previously enabled the Automation feature, the association process automatically enables it. Only the management
        account or a delegated administrator can perform this action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException IdempotencyTokenInUseException;
                IdempotentParameterMismatchException InternalServerException InvalidParameterValueException;
                NotManagementAccountException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.associate_accounts(x_amz_target, request_options=request_options))

    async def disassociate_accounts(
        self,
        x_amz_target: XAmzTargetDisassociateAccountsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates member accounts from your organization's management account, removing centralized automation
        capabilities. Once disassociated, organization rules no longer apply to the member account, and the management
        account (or delegated administrator) cannot create Automation rules for that account. Only the management
        account or a delegated administrator can perform this action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException IdempotencyTokenInUseException;
                IdempotentParameterMismatchException InternalServerException InvalidParameterValueException;
                NotManagementAccountException ServiceUnavailableException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_accounts(x_amz_target, request_options=request_options)
        )

    async def list_accounts(
        self, x_amz_target: XAmzTargetListAccountsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the accounts in your organization that are enrolled in Compute Optimizer and whether they have enabled
        Automation. Only the management account or a delegated administrator can perform this action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException; OptInRequiredException InternalServerException
                InvalidParameterValueException; NotManagementAccountException ServiceUnavailableException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_accounts(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAccountWithRawResponse:
        return self._with_raw_response


class AccountWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_accounts(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AssociateAccountsErrorBody]:
        """Associates one or more member accounts with your organization's management account, enabling centralized
        implementation of optimization actions across those accounts. Once associated, the management account (or a
        delegated administrator) can apply recommended actions to the member account. When you associate a member
        account, its organization rule mode is automatically set to "Any allowed," which permits the management account
        to create Automation rules that automatically apply actions to that account. If the member account has not
        previously enabled the Automation feature, the association process automatically enables it. Only the management
        account or a delegated administrator can perform this action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateAccounts"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_accounts_error_mapper,
            request_options=request_options,
        )

    def disassociate_accounts(
        self, x_amz_target: XAmzTargetDisassociateAccountsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisassociateAccountsErrorBody]:
        """Disassociates member accounts from your organization's management account, removing centralized automation
        capabilities. Once disassociated, organization rules no longer apply to the member account, and the management
        account (or delegated administrator) cannot create Automation rules for that account. Only the management
        account or a delegated administrator can perform this action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateAccounts"),
            headers=[
                param[XAmzTargetDisassociateAccountsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_accounts_error_mapper,
            request_options=request_options,
        )

    def list_accounts(
        self, x_amz_target: XAmzTargetListAccountsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAccountsErrorBody]:
        """Lists the accounts in your organization that are enrolled in Compute Optimizer and whether they have enabled
        Automation. Only the management account or a delegated administrator can perform this action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccounts"),
            headers=[
                param[XAmzTargetListAccountsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_accounts_error_mapper,
            request_options=request_options,
        )


class AsyncAccountWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_accounts(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AssociateAccountsErrorBody]:
        """Associates one or more member accounts with your organization's management account, enabling centralized
        implementation of optimization actions across those accounts. Once associated, the management account (or a
        delegated administrator) can apply recommended actions to the member account. When you associate a member
        account, its organization rule mode is automatically set to "Any allowed," which permits the management account
        to create Automation rules that automatically apply actions to that account. If the member account has not
        previously enabled the Automation feature, the association process automatically enables it. Only the management
        account or a delegated administrator can perform this action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateAccounts"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_accounts_error_mapper,
            request_options=request_options,
        )

    async def disassociate_accounts(
        self,
        x_amz_target: XAmzTargetDisassociateAccountsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateAccountsErrorBody]:
        """Disassociates member accounts from your organization's management account, removing centralized automation
        capabilities. Once disassociated, organization rules no longer apply to the member account, and the management
        account (or delegated administrator) cannot create Automation rules for that account. Only the management
        account or a delegated administrator can perform this action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateAccounts"),
            headers=[
                param[XAmzTargetDisassociateAccountsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_accounts_error_mapper,
            request_options=request_options,
        )

    async def list_accounts(
        self, x_amz_target: XAmzTargetListAccountsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAccountsErrorBody]:
        """Lists the accounts in your organization that are enrolled in Compute Optimizer and whether they have enabled
        Automation. Only the management account or a delegated administrator can perform this action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccounts"),
            headers=[
                param[XAmzTargetListAccountsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_accounts_error_mapper,
            request_options=request_options,
        )
