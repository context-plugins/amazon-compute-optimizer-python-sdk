from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InferredWorkloadTypesRecommendationPreferencesDetail(str, Enum):
    """The status of the inferred workload types recommendation preference. When the recommendations page is refreshed,
    a status of Active confirms that the preference is applied to the recommendations, and a status of Inactive confirms
    that the preference isn't yet applied to recommendations."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


InferredWorkloadTypesRecommendationPreferencesDetailOrStr: TypeAlias = Annotated[
    InferredWorkloadTypesRecommendationPreferencesDetail | str,
    open_enum_validator(InferredWorkloadTypesRecommendationPreferencesDetail),
]
