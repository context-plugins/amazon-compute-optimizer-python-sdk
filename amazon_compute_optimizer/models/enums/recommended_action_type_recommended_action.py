from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecommendedActionTypeRecommendedAction(str, Enum):
    """The type of action being recommended."""

    SNAPSHOT_AND_DELETE_UNATTACHED_EBS_VOLUME = "SnapshotAndDeleteUnattachedEbsVolume"
    UPGRADE_EBS_VOLUME_TYPE = "UpgradeEbsVolumeType"

    __str__ = str.__str__


RecommendedActionTypeRecommendedActionOrStr: TypeAlias = Annotated[
    RecommendedActionTypeRecommendedAction | str, open_enum_validator(RecommendedActionTypeRecommendedAction)
]
