from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociateAccountsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociateAccountsError:
    def map(self, status_code: int, content: bytes) -> DisassociateAccountsErrorBody:
        match status_code:
            case 400 | 403 | 409 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_accounts_error_mapper: Final[ErrorMapper[DisassociateAccountsErrorBody]] = _DisassociateAccountsError()
