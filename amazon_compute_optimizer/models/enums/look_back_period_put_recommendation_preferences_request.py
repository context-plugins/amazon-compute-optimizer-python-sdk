from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LookBackPeriodPutRecommendationPreferencesRequest(str, Enum):
    """The preference to control the number of days the utilization metrics of the Amazon Web Services resource are
    analyzed. When this preference isn't specified, we use the default value DAYS_14. You can only set this preference
    for the Amazon EC2 instance, Auto Scaling group, Amazon EBS volume, Amazon ECS service on Fargate, Amazon RDS DB
    instance, and Aurora DB cluster storage resource types. Lookback period preferences for Amazon EC2 instances, Amazon
    EBS volumes, Amazon ECS services, Amazon RDS DB instances, and Aurora DB cluster storage resource types can be set
    at the organization, account, a"""

    DAYS_14 = "DAYS_14"
    DAYS_32 = "DAYS_32"
    DAYS_93 = "DAYS_93"

    __str__ = str.__str__


LookBackPeriodPutRecommendationPreferencesRequestOrStr: TypeAlias = Annotated[
    LookBackPeriodPutRecommendationPreferencesRequest | str,
    open_enum_validator(LookBackPeriodPutRecommendationPreferencesRequest),
]
