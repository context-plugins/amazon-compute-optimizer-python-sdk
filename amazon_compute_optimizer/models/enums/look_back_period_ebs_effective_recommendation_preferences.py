from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LookBackPeriodEbsEffectiveRecommendationPreferences(str, Enum):
    """The number of days for which utilization metrics were analyzed for the volume."""

    DAYS_14 = "DAYS_14"
    DAYS_32 = "DAYS_32"
    DAYS_93 = "DAYS_93"

    __str__ = str.__str__


LookBackPeriodEbsEffectiveRecommendationPreferencesOrStr: TypeAlias = Annotated[
    LookBackPeriodEbsEffectiveRecommendationPreferences | str,
    open_enum_validator(LookBackPeriodEbsEffectiveRecommendationPreferences),
]
