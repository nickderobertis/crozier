

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .source_entry_type import SourceEntryType


class SourceManifestEntry(UniversalBaseModel):
    disc: typing_extensions.Annotated[str, FieldMetadata(alias="Disc"), pydantic.Field(alias="Disc")]
    disc_id: typing_extensions.Annotated[str, FieldMetadata(alias="DiscID"), pydantic.Field(alias="DiscID")]
    modified_at: typing_extensions.Annotated[str, FieldMetadata(alias="ModifiedAt"), pydantic.Field(alias="ModifiedAt")]
    path: typing_extensions.Annotated[str, FieldMetadata(alias="Path"), pydantic.Field(alias="Path")]
    playlist: typing_extensions.Annotated[str, FieldMetadata(alias="Playlist"), pydantic.Field(alias="Playlist")]
    size: typing_extensions.Annotated[int, FieldMetadata(alias="Size"), pydantic.Field(alias="Size")]
    type: typing_extensions.Annotated[SourceEntryType, FieldMetadata(alias="Type"), pydantic.Field(alias="Type")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
