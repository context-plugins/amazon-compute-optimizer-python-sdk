from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecommendedActionTypePreviewResult(str, Enum):
    """The type of recommended action being previewed."""

    SNAPSHOT_AND_DELETE_UNATTACHED_EBS_VOLUME = "SnapshotAndDeleteUnattachedEbsVolume"
    UPGRADE_EBS_VOLUME_TYPE = "UpgradeEbsVolumeType"

    __str__ = str.__str__


RecommendedActionTypePreviewResultOrStr: TypeAlias = Annotated[
    RecommendedActionTypePreviewResult | str, open_enum_validator(RecommendedActionTypePreviewResult)
]
