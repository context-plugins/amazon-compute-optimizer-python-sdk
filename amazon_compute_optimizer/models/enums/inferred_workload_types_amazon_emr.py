from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InferredWorkloadTypesAmazonEmr(str, Enum):
    AMAZON_EMR = "AmazonEmr"
    APACHE_CASSANDRA = "ApacheCassandra"
    APACHE_HADOOP = "ApacheHadoop"
    MEMCACHED = "Memcached"
    NGINX = "Nginx"
    POSTGRE_SQL = "PostgreSql"
    REDIS = "Redis"
    KAFKA = "Kafka"
    SQL_SERVER = "SQLServer"

    __str__ = str.__str__


InferredWorkloadTypesAmazonEmrOrStr: TypeAlias = Annotated[
    InferredWorkloadTypesAmazonEmr | str, open_enum_validator(InferredWorkloadTypesAmazonEmr)
]
