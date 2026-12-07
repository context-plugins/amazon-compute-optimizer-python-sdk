from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeIdleRecommendationError(str, Enum):
    """The type of resource associated with the error."""

    EC2_INSTANCE = "EC2Instance"
    AUTO_SCALING_GROUP = "AutoScalingGroup"
    EBS_VOLUME = "EBSVolume"
    ECS_SERVICE = "ECSService"
    RDSDB_INSTANCE = "RDSDBInstance"
    NAT_GATEWAY = "NatGateway"
    DYNAMO_DB_TABLE = "DynamoDBTable"
    ELASTI_CACHE_CLUSTER = "ElastiCacheCluster"
    MEMORY_DB_CLUSTER = "MemoryDBCluster"
    DOCUMENT_DB_CLUSTER = "DocumentDBCluster"
    WORK_SPACES = "WorkSpaces"
    SAGE_MAKER_ENDPOINT = "SageMakerEndpoint"

    __str__ = str.__str__


ResourceTypeIdleRecommendationErrorOrStr: TypeAlias = Annotated[
    ResourceTypeIdleRecommendationError | str, open_enum_validator(ResourceTypeIdleRecommendationError)
]
