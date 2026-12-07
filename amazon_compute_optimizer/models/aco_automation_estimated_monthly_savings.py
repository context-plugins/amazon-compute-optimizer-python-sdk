from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.savings_estimation_mode import SavingsEstimationModeOrStr


class AcoAutomationEstimatedMonthlySavings(SdkBaseModel):
    currency: str
    """The currency of the estimated savings."""

    before_discount_savings: float = Field(alias="beforeDiscountSavings")
    """The estimated monthly savings before applying any discounts."""

    after_discount_savings: float = Field(alias="afterDiscountSavings")
    """The estimated monthly savings after applying any discounts."""

    savings_estimation_mode: SavingsEstimationModeOrStr = Field(alias="savingsEstimationMode")
    """The mode used to calculate savings, either BeforeDiscount or AfterDiscount."""


class AcoAutomationEstimatedMonthlySavingsDict(TypedDict):
    currency: str
    before_discount_savings: float
    after_discount_savings: float
    savings_estimation_mode: SavingsEstimationModeOrStr
