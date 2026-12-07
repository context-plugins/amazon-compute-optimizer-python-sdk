from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .db_storage_configuration import DbStorageConfiguration, DbStorageConfigurationDict
from .enums.current_instance_performance_risk import CurrentInstancePerformanceRiskOrStr
from .enums.current_storage_estimated_monthly_volume_io_ps_cost_variation import (
    CurrentStorageEstimatedMonthlyVolumeIoPsCostVariationOrStr,
)
from .enums.idle_aws_compute_optimizer_operations_api import IdleAwsComputeOptimizerOperationsApiOrStr
from .enums.instance_finding import InstanceFindingOrStr
from .enums.instance_finding_reason_code import InstanceFindingReasonCodeOrStr
from .enums.storage_finding import StorageFindingOrStr
from .enums.storage_finding_reason_code import StorageFindingReasonCodeOrStr
from .rds_effective_recommendation_preferences import (
    RdsEffectiveRecommendationPreferences,
    RdsEffectiveRecommendationPreferencesDict,
)
from .rdsdb_instance_recommendation_option import (
    RdsdbInstanceRecommendationOption,
    RdsdbInstanceRecommendationOptionDict,
)
from .rdsdb_storage_recommendation_option import RdsdbStorageRecommendationOption, RdsdbStorageRecommendationOptionDict
from .rdsdb_utilization_metric import RdsdbUtilizationMetric, RdsdbUtilizationMetricDict
from .tag_model import TagModel, TagModelDict


class RdsdbRecommendation(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The ARN of the current Amazon Aurora or RDS database. The following is the format of the ARN:
    arn:aws:rds:{region}:{accountId}:db:{resourceName}"""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID of the Amazon Aurora or RDS database."""

    engine: Optional[str] = UNSET
    """The engine of the DB instance."""

    engine_version: Optional[str] = Field(default=UNSET, alias="engineVersion")
    """The database engine version."""

    promotion_tier: Optional[int] = Field(default=UNSET, alias="promotionTier")
    """The promotion tier for the Aurora instance."""

    current_db_instance_class: Optional[str] = Field(default=UNSET, alias="currentDBInstanceClass")
    """The DB instance class of the current Aurora or RDS DB instance."""

    current_storage_configuration: Optional[DbStorageConfiguration] = Field(
        default=UNSET, alias="currentStorageConfiguration"
    )
    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="dbClusterIdentifier")
    """The identifier for DB cluster."""

    idle: Optional[IdleAwsComputeOptimizerOperationsApiOrStr] = UNSET
    """This indicates if the DB instance is idle or not."""

    instance_finding: Optional[InstanceFindingOrStr] = Field(default=UNSET, alias="instanceFinding")
    """The finding classification of an Amazon Aurora and RDS DB instance. For more information about finding
    classifications, see Finding classifications for Aurora and RDS databases in the Compute Optimizer User Guide."""

    storage_finding: Optional[StorageFindingOrStr] = Field(default=UNSET, alias="storageFinding")
    """The finding classification of Amazon RDS DB instance storage. For more information about finding classifications,
    see Finding classifications for Aurora and RDS databases in the Compute Optimizer User Guide."""

    instance_finding_reason_codes: Optional[list[InstanceFindingReasonCodeOrStr]] = Field(
        default=UNSET, alias="instanceFindingReasonCodes"
    )
    """The reason for the finding classification of a DB instance."""

    current_instance_performance_risk: Optional[CurrentInstancePerformanceRiskOrStr] = Field(
        default=UNSET, alias="currentInstancePerformanceRisk"
    )
    """The performance risk for the current DB instance."""

    current_storage_estimated_monthly_volume_iops_cost_variation: Optional[
        CurrentStorageEstimatedMonthlyVolumeIoPsCostVariationOrStr
    ] = Field(default=UNSET, alias="currentStorageEstimatedMonthlyVolumeIOPsCostVariation")
    """The level of variation in monthly I/O costs for the current DB storage configuration."""

    storage_finding_reason_codes: Optional[list[StorageFindingReasonCodeOrStr]] = Field(
        default=UNSET, alias="storageFindingReasonCodes"
    )
    """The reason for the finding classification of RDS DB instance storage."""

    instance_recommendation_options: Optional[list[RdsdbInstanceRecommendationOption]] = Field(
        default=UNSET, alias="instanceRecommendationOptions"
    )
    """An array of objects that describe the recommendation options for the RDS DB instance."""

    storage_recommendation_options: Optional[list[RdsdbStorageRecommendationOption]] = Field(
        default=UNSET, alias="storageRecommendationOptions"
    )
    """An array of objects that describe the recommendation options for DB instance storage."""

    utilization_metrics: Optional[list[RdsdbUtilizationMetric]] = Field(default=UNSET, alias="utilizationMetrics")
    """An array of objects that describe the utilization metrics of the DB instance."""

    effective_recommendation_preferences: Optional[RdsEffectiveRecommendationPreferences] = Field(
        default=UNSET, alias="effectiveRecommendationPreferences"
    )
    lookback_period_in_days: Optional[float] = Field(default=UNSET, alias="lookbackPeriodInDays")
    """The number of days the DB instance utilization metrics were analyzed."""

    last_refresh_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRefreshTimestamp")
    """The timestamp of when the DB instance recommendation was last generated."""

    tags: Optional[list[TagModel]] = UNSET
    """A list of tags assigned to your DB instance recommendations."""


class RdsdbRecommendationDict(TypedDict):
    resource_arn: NotRequired[str]
    account_id: NotRequired[str]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    promotion_tier: NotRequired[int]
    current_db_instance_class: NotRequired[str]
    current_storage_configuration: NotRequired[DbStorageConfigurationDict]
    db_cluster_identifier: NotRequired[str]
    idle: NotRequired[IdleAwsComputeOptimizerOperationsApiOrStr]
    instance_finding: NotRequired[InstanceFindingOrStr]
    storage_finding: NotRequired[StorageFindingOrStr]
    instance_finding_reason_codes: NotRequired[list[InstanceFindingReasonCodeOrStr]]
    current_instance_performance_risk: NotRequired[CurrentInstancePerformanceRiskOrStr]
    current_storage_estimated_monthly_volume_iops_cost_variation: NotRequired[
        CurrentStorageEstimatedMonthlyVolumeIoPsCostVariationOrStr
    ]
    storage_finding_reason_codes: NotRequired[list[StorageFindingReasonCodeOrStr]]
    instance_recommendation_options: NotRequired[list[RdsdbInstanceRecommendationOptionDict]]
    storage_recommendation_options: NotRequired[list[RdsdbStorageRecommendationOptionDict]]
    utilization_metrics: NotRequired[list[RdsdbUtilizationMetricDict]]
    effective_recommendation_preferences: NotRequired[RdsEffectiveRecommendationPreferencesDict]
    lookback_period_in_days: NotRequired[float]
    last_refresh_timestamp: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
