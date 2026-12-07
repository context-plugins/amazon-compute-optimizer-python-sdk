from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LookBackPeriodRecommendationPreferencesDetail(str, Enum):
    """The preference to control the number of days the utilization metrics of the Amazon Web Services resource are
    analyzed. If the preference isn’t set, this object is null."""

    DAYS_14 = "DAYS_14"
    DAYS_32 = "DAYS_32"
    DAYS_93 = "DAYS_93"

    __str__ = str.__str__


LookBackPeriodRecommendationPreferencesDetailOrStr: TypeAlias = Annotated[
    LookBackPeriodRecommendationPreferencesDetail | str,
    open_enum_validator(LookBackPeriodRecommendationPreferencesDetail),
]
