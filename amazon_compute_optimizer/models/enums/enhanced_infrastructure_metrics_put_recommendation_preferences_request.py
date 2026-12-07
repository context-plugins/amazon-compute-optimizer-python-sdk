from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnhancedInfrastructureMetricsPutRecommendationPreferencesRequest(str, Enum):
    """The status of the enhanced infrastructure metrics recommendation preference to create or update. Specify the
    Active status to activate the preference, or specify Inactive to deactivate the preference. For more information,
    see Enhanced infrastructure metrics in the Compute Optimizer User Guide."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


EnhancedInfrastructureMetricsPutRecommendationPreferencesRequestOrStr: TypeAlias = Annotated[
    EnhancedInfrastructureMetricsPutRecommendationPreferencesRequest | str,
    open_enum_validator(EnhancedInfrastructureMetricsPutRecommendationPreferencesRequest),
]
