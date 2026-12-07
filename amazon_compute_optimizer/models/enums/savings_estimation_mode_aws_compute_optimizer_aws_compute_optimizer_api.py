from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SavingsEstimationModeAwsComputeOptimizerAwsComputeOptimizerApi(str, Enum):
    """Describes the savings estimation mode used for calculating savings opportunity. Only the account manager or
    delegated administrator of your organization can activate this preference."""

    AFTER_DISCOUNTS = "AfterDiscounts"
    BEFORE_DISCOUNTS = "BeforeDiscounts"

    __str__ = str.__str__


SavingsEstimationModeAwsComputeOptimizerAwsComputeOptimizerApiOrStr: TypeAlias = Annotated[
    SavingsEstimationModeAwsComputeOptimizerAwsComputeOptimizerApi | str,
    open_enum_validator(SavingsEstimationModeAwsComputeOptimizerAwsComputeOptimizerApi),
]
