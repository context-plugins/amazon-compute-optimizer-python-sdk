from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecommendedActionType(str, Enum):
    SNAPSHOT_AND_DELETE_UNATTACHED_EBS_VOLUME = "SnapshotAndDeleteUnattachedEbsVolume"
    UPGRADE_EBS_VOLUME_TYPE = "UpgradeEbsVolumeType"

    __str__ = str.__str__


RecommendedActionTypeOrStr: TypeAlias = Annotated[
    RecommendedActionType | str, open_enum_validator(RecommendedActionType)
]
