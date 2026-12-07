from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeAwsComputeOptimizerAwsComputeOptimizerApi(str, Enum):
    """The target resource type of the recommendation preference to delete. The Ec2Instance option encompasses
    standalone instances and instances that are part of Auto Scaling groups. The AutoScalingGroup option encompasses
    only instances that are part of an Auto Scaling group."""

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


ResourceTypeAwsComputeOptimizerAwsComputeOptimizerApiOrStr: TypeAlias = Annotated[
    ResourceTypeAwsComputeOptimizerAwsComputeOptimizerApi | str,
    open_enum_validator(ResourceTypeAwsComputeOptimizerAwsComputeOptimizerApi),
]
