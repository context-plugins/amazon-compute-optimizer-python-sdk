from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssociateAccountsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssociateAccountsError:
    def map(self, status_code: int, content: bytes) -> AssociateAccountsErrorBody:
        match status_code:
            case 400 | 403 | 409 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


associate_accounts_error_mapper: Final[ErrorMapper[AssociateAccountsErrorBody]] = _AssociateAccountsError()
