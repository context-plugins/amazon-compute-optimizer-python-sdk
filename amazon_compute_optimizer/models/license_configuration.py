from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.license_edition import LicenseEditionOrStr
from .enums.license_model import LicenseModelOrStr
from .enums.license_name import LicenseNameOrStr
from .metric_source import MetricSource, MetricSourceDict


class LicenseConfiguration(SdkBaseModel):
    number_of_cores: Optional[int] = Field(default=UNSET, alias="numberOfCores")
    """The current number of cores associated with the instance."""

    instance_type: Optional[str] = Field(default=UNSET, alias="instanceType")
    """The instance type used in the license."""

    operating_system: Optional[str] = Field(default=UNSET, alias="operatingSystem")
    """The operating system of the instance."""

    license_edition: Optional[LicenseEditionOrStr] = Field(default=UNSET, alias="licenseEdition")
    """The edition of the license for the application that runs on the instance."""

    license_name: Optional[LicenseNameOrStr] = Field(default=UNSET, alias="licenseName")
    """The name of the license for the application that runs on the instance."""

    license_model: Optional[LicenseModelOrStr] = Field(default=UNSET, alias="licenseModel")
    """The license type associated with the instance."""

    license_version: Optional[str] = Field(default=UNSET, alias="licenseVersion")
    """The version of the license for the application that runs on the instance."""

    metrics_source: Optional[list[MetricSource]] = Field(default=UNSET, alias="metricsSource")
    """The list of metric sources required to generate recommendations for commercial software licenses."""


class LicenseConfigurationDict(TypedDict):
    number_of_cores: NotRequired[int]
    instance_type: NotRequired[str]
    operating_system: NotRequired[str]
    license_edition: NotRequired[LicenseEditionOrStr]
    license_name: NotRequired[LicenseNameOrStr]
    license_model: NotRequired[LicenseModelOrStr]
    license_version: NotRequired[str]
    metrics_source: NotRequired[list[MetricSourceDict]]
