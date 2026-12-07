from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecommendationPreferenceName(str, Enum):
    ENHANCED_INFRASTRUCTURE_METRICS = "EnhancedInfrastructureMetrics"
    INFERRED_WORKLOAD_TYPES = "InferredWorkloadTypes"
    EXTERNAL_METRICS_PREFERENCE = "ExternalMetricsPreference"
    LOOK_BACK_PERIOD_PREFERENCE = "LookBackPeriodPreference"
    PREFERRED_RESOURCES = "PreferredResources"
    UTILIZATION_PREFERENCES = "UtilizationPreferences"

    __str__ = str.__str__


RecommendationPreferenceNameOrStr: TypeAlias = Annotated[
    RecommendationPreferenceName | str, open_enum_validator(RecommendationPreferenceName)
]
