from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnhancedInfrastructureMetrics(str, Enum):
    """Describes the activation status of the enhanced infrastructure metrics preference. A status of Active confirms
    that the preference is applied in the latest recommendation refresh, and a status of Inactive confirms that it's not
    yet applied to recommendations. For more information, see Enhanced infrastructure metrics in the Compute Optimizer
    User Guide."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


EnhancedInfrastructureMetricsOrStr: TypeAlias = Annotated[
    EnhancedInfrastructureMetrics | str, open_enum_validator(EnhancedInfrastructureMetrics)
]
