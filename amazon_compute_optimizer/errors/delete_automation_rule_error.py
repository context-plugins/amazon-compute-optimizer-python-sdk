from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAutomationRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAutomationRuleError:
    def map(self, status_code: int, content: bytes) -> DeleteAutomationRuleErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_automation_rule_error_mapper: Final[ErrorMapper[DeleteAutomationRuleErrorBody]] = _DeleteAutomationRuleError()
