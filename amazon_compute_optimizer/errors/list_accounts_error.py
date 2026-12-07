from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAccountsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAccountsError:
    def map(self, status_code: int, content: bytes) -> ListAccountsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_accounts_error_mapper: Final[ErrorMapper[ListAccountsErrorBody]] = _ListAccountsError()
