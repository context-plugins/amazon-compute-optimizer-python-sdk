from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRecommendedActions(str, Enum):
    COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_RECOMMENDED_ACTIONS = "ComputeOptimizerAutomationService.ListRecommendedActions"

    __str__ = str.__str__


XAmzTargetListRecommendedActionsOrStr: TypeAlias = Annotated[
    XAmzTargetListRecommendedActions | str, open_enum_validator(XAmzTargetListRecommendedActions)
]
