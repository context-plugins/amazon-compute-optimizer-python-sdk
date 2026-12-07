from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnhancedInfrastructureMetricsGetEffectiveRecommendationPreferencesResponse(str, Enum):
    """The status of the enhanced infrastructure metrics recommendation preference. Considers all applicable preferences
    that you might have set at the resource, account, and organization level. A status of Active confirms that the
    preference is applied in the latest recommendation refresh, and a status of Inactive confirms that it's not yet
    applied to recommendations. To validate whether the preference is applied to your last generated set of
    recommendations, review the effectiveRecommendationPreferences value in the response of the
    GetAutoScalingGroupRecommendations and GetEC2InstanceRecommendation"""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


EnhancedInfrastructureMetricsGetEffectiveRecommendationPreferencesResponseOrStr: TypeAlias = Annotated[
    EnhancedInfrastructureMetricsGetEffectiveRecommendationPreferencesResponse | str,
    open_enum_validator(EnhancedInfrastructureMetricsGetEffectiveRecommendationPreferencesResponse),
]
