from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LookBackPeriodEcsEffectiveRecommendationPreferences(str, Enum):
    """The number of days the Amazon ECS service utilization metrics were analyzed."""

    DAYS_14 = "DAYS_14"
    DAYS_32 = "DAYS_32"
    DAYS_93 = "DAYS_93"

    __str__ = str.__str__


LookBackPeriodEcsEffectiveRecommendationPreferencesOrStr: TypeAlias = Annotated[
    LookBackPeriodEcsEffectiveRecommendationPreferences | str,
    open_enum_validator(LookBackPeriodEcsEffectiveRecommendationPreferences),
]
