from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LookBackPeriodGetEffectiveRecommendationPreferencesResponse(str, Enum):
    """The number of days the utilization metrics of the Amazon Web Services resource are analyzed. To validate that the
    preference is applied to your last generated set of recommendations, review the effectiveRecommendationPreferences
    value in the response of the GetAutoScalingGroupRecommendations, GetEC2InstanceRecommendations,
    GetEBSVolumeRecommendations, GetECSServiceRecommendations, or GetRDSDatabaseRecommendations actions."""

    DAYS_14 = "DAYS_14"
    DAYS_32 = "DAYS_32"
    DAYS_93 = "DAYS_93"

    __str__ = str.__str__


LookBackPeriodGetEffectiveRecommendationPreferencesResponseOrStr: TypeAlias = Annotated[
    LookBackPeriodGetEffectiveRecommendationPreferencesResponse | str,
    open_enum_validator(LookBackPeriodGetEffectiveRecommendationPreferencesResponse),
]
