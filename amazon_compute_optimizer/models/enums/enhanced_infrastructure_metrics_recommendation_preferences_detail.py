from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnhancedInfrastructureMetricsRecommendationPreferencesDetail(str, Enum):
    """The status of the enhanced infrastructure metrics recommendation preference. When the recommendations page is
    refreshed, a status of Active confirms that the preference is applied to the recommendations, and a status of
    Inactive confirms that the preference isn't yet applied to recommendations. For more information, see Enhanced
    infrastructure metrics in the Compute Optimizer User Guide."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


EnhancedInfrastructureMetricsRecommendationPreferencesDetailOrStr: TypeAlias = Annotated[
    EnhancedInfrastructureMetricsRecommendationPreferencesDetail | str,
    open_enum_validator(EnhancedInfrastructureMetricsRecommendationPreferencesDetail),
]
