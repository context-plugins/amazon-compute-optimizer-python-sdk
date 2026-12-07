from __future__ import annotations

from typing import TypeAlias

from pydantic import BaseModel, ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UrlTemplate, param


class DefaultConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://aco-automation.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAwsComputeOptimizerAwsComputeOptimizerApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://compute-optimizer.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAwsComputeOptimizerAwsComputeOptimizerApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    default: DefaultConfig = Field(default_factory=DefaultConfig)
    default_aws_compute_optimizer_aws_compute_optimizer_api: (
        DefaultAwsComputeOptimizerAwsComputeOptimizerApiConfig
    ) = Field(default_factory=DefaultAwsComputeOptimizerAwsComputeOptimizerApiConfig)

    @classmethod
    def coerce(cls, value: ServerConfigOrDict | None) -> ServerConfig:
        if isinstance(value, cls):
            return value
        return cls.model_validate(value if value is not None else {})


class ServerConfigDict(TypedDict):
    default: NotRequired[DefaultConfigDict]
    default_aws_compute_optimizer_aws_compute_optimizer_api: NotRequired[
        DefaultAwsComputeOptimizerAwsComputeOptimizerApiConfigDict
    ]


ServerConfigOrDict: TypeAlias = ServerConfig | ServerConfigDict
