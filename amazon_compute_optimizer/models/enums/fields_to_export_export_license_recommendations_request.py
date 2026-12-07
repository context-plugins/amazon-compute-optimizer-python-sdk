from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FieldsToExportExportLicenseRecommendationsRequest(str, Enum):
    ACCOUNT_ID = "AccountId"
    RESOURCE_ARN = "ResourceArn"
    LOOKBACK_PERIOD_IN_DAYS = "LookbackPeriodInDays"
    LAST_REFRESH_TIMESTAMP = "LastRefreshTimestamp"
    FINDING = "Finding"
    FINDING_REASON_CODES = "FindingReasonCodes"
    CURRENT_LICENSE_CONFIGURATION_NUMBER_OF_CORES = "CurrentLicenseConfigurationNumberOfCores"
    CURRENT_LICENSE_CONFIGURATION_INSTANCE_TYPE = "CurrentLicenseConfigurationInstanceType"
    CURRENT_LICENSE_CONFIGURATION_OPERATING_SYSTEM = "CurrentLicenseConfigurationOperatingSystem"
    CURRENT_LICENSE_CONFIGURATION_LICENSE_NAME = "CurrentLicenseConfigurationLicenseName"
    CURRENT_LICENSE_CONFIGURATION_LICENSE_EDITION = "CurrentLicenseConfigurationLicenseEdition"
    CURRENT_LICENSE_CONFIGURATION_LICENSE_MODEL = "CurrentLicenseConfigurationLicenseModel"
    CURRENT_LICENSE_CONFIGURATION_LICENSE_VERSION = "CurrentLicenseConfigurationLicenseVersion"
    CURRENT_LICENSE_CONFIGURATION_METRICS_SOURCE = "CurrentLicenseConfigurationMetricsSource"
    RECOMMENDATION_OPTIONS_OPERATING_SYSTEM = "RecommendationOptionsOperatingSystem"
    RECOMMENDATION_OPTIONS_LICENSE_EDITION = "RecommendationOptionsLicenseEdition"
    RECOMMENDATION_OPTIONS_LICENSE_MODEL = "RecommendationOptionsLicenseModel"
    RECOMMENDATION_OPTIONS_SAVINGS_OPPORTUNITY_PERCENTAGE = "RecommendationOptionsSavingsOpportunityPercentage"
    RECOMMENDATION_OPTIONS_ESTIMATED_MONTHLY_SAVINGS_CURRENCY = "RecommendationOptionsEstimatedMonthlySavingsCurrency"
    RECOMMENDATION_OPTIONS_ESTIMATED_MONTHLY_SAVINGS_VALUE = "RecommendationOptionsEstimatedMonthlySavingsValue"
    TAGS = "Tags"

    __str__ = str.__str__


FieldsToExportExportLicenseRecommendationsRequestOrStr: TypeAlias = Annotated[
    FieldsToExportExportLicenseRecommendationsRequest | str,
    open_enum_validator(FieldsToExportExportLicenseRecommendationsRequest),
]
