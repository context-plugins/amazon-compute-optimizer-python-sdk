from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecommendationResourceType(str, Enum):
    """The resource type that the recommendation summary applies to."""

    EC2_INSTANCE = "Ec2Instance"
    AUTO_SCALING_GROUP = "AutoScalingGroup"
    EBS_VOLUME = "EbsVolume"
    LAMBDA_FUNCTION = "LambdaFunction"
    ECS_SERVICE = "EcsService"
    LICENSE = "License"
    RDS_DB_INSTANCE = "RdsDBInstance"
    RDS_DB_INSTANCE_STORAGE = "RdsDBInstanceStorage"
    AURORA_DB_CLUSTER_STORAGE = "AuroraDBClusterStorage"
    NAT_GATEWAY = "NatGateway"
    DYNAMO_DB_TABLE = "DynamoDBTable"
    ELASTI_CACHE_CLUSTER = "ElastiCacheCluster"
    MEMORY_DB_CLUSTER = "MemoryDBCluster"
    DOCUMENT_DB_CLUSTER = "DocumentDBCluster"
    WORK_SPACES = "WorkSpaces"
    SAGE_MAKER_ENDPOINT = "SageMakerEndpoint"

    __str__ = str.__str__


RecommendationResourceTypeOrStr: TypeAlias = Annotated[
    RecommendationResourceType | str, open_enum_validator(RecommendationResourceType)
]
