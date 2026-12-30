

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ClusterDatabasePartitionTemplatePartBucketValue(UniversalBaseModel):
    tag_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tagName"),
        pydantic.Field(
            alias="tagName", description="The name of the tag used to derive the bucket the data belongs in"
        ),
    ] = None
    """
    The name of the tag used to derive the bucket the data belongs in
    """

    number_of_buckets: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numberOfBuckets"),
        pydantic.Field(alias="numberOfBuckets", description="The number of buckets tag values are distributed across"),
    ] = None
    """
    The number of buckets tag values are distributed across
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
