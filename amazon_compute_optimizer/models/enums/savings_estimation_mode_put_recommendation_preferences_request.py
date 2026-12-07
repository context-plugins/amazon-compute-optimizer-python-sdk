from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SavingsEstimationModePutRecommendationPreferencesRequest(str, Enum):
    """The status of the savings estimation mode preference to create or update. Specify the AfterDiscounts status to
    activate the preference, or specify BeforeDiscounts to deactivate the preference. Only the account manager or
    delegated administrator of your organization can activate this preference. For more information, see Savings
    estimation mode in the Compute Optimizer User Guide."""

    AFTER_DISCOUNTS = "AfterDiscounts"
    BEFORE_DISCOUNTS = "BeforeDiscounts"

    __str__ = str.__str__


SavingsEstimationModePutRecommendationPreferencesRequestOrStr: TypeAlias = Annotated[
    SavingsEstimationModePutRecommendationPreferencesRequest | str,
    open_enum_validator(SavingsEstimationModePutRecommendationPreferencesRequest),
]
