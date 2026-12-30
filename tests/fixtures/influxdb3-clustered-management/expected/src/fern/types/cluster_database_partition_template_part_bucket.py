

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cluster_database_partition_template_part_bucket_value import ClusterDatabasePartitionTemplatePartBucketValue


class ClusterDatabasePartitionTemplatePartBucket(UniversalBaseModel):
    """
    A bucketing matcher that sorts data through a uniform hash function on the values of the given tag name.

    If a row does not contain a value for the specified tag name, the NULL/missing partition key part `!` is rendered.
    """

    value: typing.Optional[ClusterDatabasePartitionTemplatePartBucketValue] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
