

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IndexingDocjoinerDataVersionVersionInfo(UniversalBaseModel):
    consideration_timestamp_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="considerationTimestampMicros"),
        pydantic.Field(
            alias="considerationTimestampMicros",
            description="Sometimes, a piece of data may not exist for a document (and we don't want to delete it), so timestamp_micros won't exist. However, consideration_timestamp_micros will be set to indicate we tried to update that piece of data for tracking purposes.",
        ),
    ] = None
    """
    Sometimes, a piece of data may not exist for a document (and we don't want to delete it), so timestamp_micros won't exist. However, consideration_timestamp_micros will be set to indicate we tried to update that piece of data for tracking purposes.
    """

    human_readable_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="humanReadableVersion"), pydantic.Field(alias="humanReadableVersion")
    ] = None
    timestamp_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timestampMicros"),
        pydantic.Field(
            alias="timestampMicros",
            description="The timestamp when a piece of data is updated (or deleted if the data doesn't exist in the update).",
        ),
    ] = None
    """
    The timestamp when a piece of data is updated (or deleted if the data doesn't exist in the update).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
