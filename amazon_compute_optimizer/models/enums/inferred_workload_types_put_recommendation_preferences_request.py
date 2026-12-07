from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InferredWorkloadTypesPutRecommendationPreferencesRequest(str, Enum):
    """The status of the inferred workload types recommendation preference to create or update. The inferred workload
    type feature is active by default. To deactivate it, create a recommendation preference. Specify the Inactive status
    to deactivate the feature, or specify Active to activate it. For more information, see Inferred workload types in
    the Compute Optimizer User Guide."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


InferredWorkloadTypesPutRecommendationPreferencesRequestOrStr: TypeAlias = Annotated[
    InferredWorkloadTypesPutRecommendationPreferencesRequest | str,
    open_enum_validator(InferredWorkloadTypesPutRecommendationPreferencesRequest),
]
