from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.inferred_workload_types_amazon_emr import InferredWorkloadTypesAmazonEmrOrStr
from .estimated_monthly_savings import EstimatedMonthlySavings, EstimatedMonthlySavingsDict


class InferredWorkloadSaving(SdkBaseModel):
    inferred_workload_types: Optional[list[InferredWorkloadTypesAmazonEmrOrStr]] = Field(
        default=UNSET, alias="inferredWorkloadTypes"
    )
    """The applications that might be running on the instance as inferred by Compute Optimizer. Compute Optimizer can
    infer if one of the following applications might be running on the instance: AmazonEmr - Infers that Amazon EMR
    might be running on the instance. ApacheCassandra - Infers that Apache Cassandra might be running on the instance.
    ApacheHadoop - Infers that Apache Hadoop might be running on the instance. Memcached - Infers that Memcached might
    be running on the instance. NGINX - Infers that NGINX might be running on the instance. PostgreSql - Infers that
    PostgreSQL might be running on the"""

    estimated_monthly_savings: Optional[EstimatedMonthlySavings] = Field(default=UNSET, alias="estimatedMonthlySavings")


class InferredWorkloadSavingDict(TypedDict):
    inferred_workload_types: NotRequired[list[InferredWorkloadTypesAmazonEmrOrStr]]
    estimated_monthly_savings: NotRequired[EstimatedMonthlySavingsDict]
