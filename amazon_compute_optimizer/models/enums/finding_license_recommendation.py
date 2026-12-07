from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FindingLicenseRecommendation(str, Enum):
    """The finding classification for an instance that runs on a license. Findings include: InsufficentMetrics — When
    Compute Optimizer detects that your CloudWatch Application Insights isn't enabled or is enabled with insufficient
    permissions. NotOptimized — When Compute Optimizer detects that your EC2 infrastructure isn't using any of the SQL
    server license features you're paying for, a license is considered not optimized. Optimized — When Compute Optimizer
    detects that all specifications of your license meet the performance requirements of your workload."""

    INSUFFICIENT_METRICS = "InsufficientMetrics"
    OPTIMIZED = "Optimized"
    NOT_OPTIMIZED = "NotOptimized"

    __str__ = str.__str__


FindingLicenseRecommendationOrStr: TypeAlias = Annotated[
    FindingLicenseRecommendation | str, open_enum_validator(FindingLicenseRecommendation)
]
