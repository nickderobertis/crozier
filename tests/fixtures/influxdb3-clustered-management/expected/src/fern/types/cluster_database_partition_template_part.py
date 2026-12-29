

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cluster_database_partition_template_part_bucket_value import ClusterDatabasePartitionTemplatePartBucketValue


class ClusterDatabasePartitionTemplatePart_Tag(UniversalBaseModel):
    """
    A sub-part of a `PartitionTemplate`
    """

    type: typing.Literal["tag"] = "tag"
    value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ClusterDatabasePartitionTemplatePart_Time(UniversalBaseModel):
    """
    A sub-part of a `PartitionTemplate`
    """

    type: typing.Literal["time"] = "time"
    value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ClusterDatabasePartitionTemplatePart_Bucket(UniversalBaseModel):
    """
    A sub-part of a `PartitionTemplate`
    """

    type: typing.Literal["bucket"] = "bucket"
    value: typing.Optional[ClusterDatabasePartitionTemplatePartBucketValue] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ClusterDatabasePartitionTemplatePart = typing_extensions.Annotated[
    typing.Union[
        ClusterDatabasePartitionTemplatePart_Tag,
        ClusterDatabasePartitionTemplatePart_Time,
        ClusterDatabasePartitionTemplatePart_Bucket,
    ],
    pydantic.Field(discriminator="type"),
]
