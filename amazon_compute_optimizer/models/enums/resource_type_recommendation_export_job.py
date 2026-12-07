from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeRecommendationExportJob(str, Enum):
    """The resource type of the exported recommendations."""

    EC2_INSTANCE = "Ec2Instance"
    AUTO_SCALING_GROUP = "AutoScalingGroup"
    EBS_VOLUME = "EbsVolume"
    LAMBDA_FUNCTION = "LambdaFunction"
    NOT_APPLICABLE = "NotApplicable"
    ECS_SERVICE = "EcsService"
    LICENSE = "License"
    RDS_DB_INSTANCE = "RdsDBInstance"
    AURORA_DB_CLUSTER_STORAGE = "AuroraDBClusterStorage"
    IDLE = "Idle"

    __str__ = str.__str__


ResourceTypeRecommendationExportJobOrStr: TypeAlias = Annotated[
    ResourceTypeRecommendationExportJob | str, open_enum_validator(ResourceTypeRecommendationExportJob)
]
