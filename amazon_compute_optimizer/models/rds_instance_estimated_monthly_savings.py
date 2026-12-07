from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency import CurrencyOrStr


class RdsInstanceEstimatedMonthlySavings(SdkBaseModel):
    currency: Optional[CurrencyOrStr] = UNSET
    """The currency of the estimated monthly savings."""

    value: Optional[float] = UNSET
    """The value of the estimated monthly savings for DB instances."""


class RdsInstanceEstimatedMonthlySavingsDict(TypedDict):
    currency: NotRequired[CurrencyOrStr]
    value: NotRequired[float]
