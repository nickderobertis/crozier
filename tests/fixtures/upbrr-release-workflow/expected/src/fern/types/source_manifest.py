

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .playlist_info import PlaylistInfo
from .source_classification import SourceClassification
from .source_manifest_entry import SourceManifestEntry


class SourceManifest(UniversalBaseModel):
    classification: typing_extensions.Annotated[
        SourceClassification, FieldMetadata(alias="Classification"), pydantic.Field(alias="Classification")
    ]
    entries: typing_extensions.Annotated[
        typing.List[SourceManifestEntry], FieldMetadata(alias="Entries"), pydantic.Field(alias="Entries")
    ]
    selected_playlists: typing_extensions.Annotated[
        typing.List[PlaylistInfo], FieldMetadata(alias="SelectedPlaylists"), pydantic.Field(alias="SelectedPlaylists")
    ]
    size: typing_extensions.Annotated[int, FieldMetadata(alias="Size"), pydantic.Field(alias="Size")]
    source_path: typing_extensions.Annotated[str, FieldMetadata(alias="SourcePath"), pydantic.Field(alias="SourcePath")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
