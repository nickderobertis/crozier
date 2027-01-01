

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .canonical_category import CanonicalCategory
from .external_id_overrides import ExternalIdOverrides
from .metadata_overrides import MetadataOverrides
from .playlist_instruction import PlaylistInstruction
from .release_name_overrides import ReleaseNameOverrides


class ReleaseFactInstructions(UniversalBaseModel):
    bluray_release_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="BlurayReleaseID"), pydantic.Field(alias="BlurayReleaseID")
    ]
    category: typing_extensions.Annotated[
        typing.Optional[CanonicalCategory], FieldMetadata(alias="Category"), pydantic.Field(alias="Category")
    ] = None
    identity: typing_extensions.Annotated[
        ExternalIdOverrides, FieldMetadata(alias="Identity"), pydantic.Field(alias="Identity")
    ]
    metadata: typing_extensions.Annotated[
        MetadataOverrides, FieldMetadata(alias="Metadata"), pydantic.Field(alias="Metadata")
    ]
    playlist: typing_extensions.Annotated[
        PlaylistInstruction, FieldMetadata(alias="Playlist"), pydantic.Field(alias="Playlist")
    ]
    release_name: typing_extensions.Annotated[
        ReleaseNameOverrides, FieldMetadata(alias="ReleaseName"), pydantic.Field(alias="ReleaseName")
    ]
    source_lookup: typing_extensions.Annotated[
        str, FieldMetadata(alias="SourceLookup"), pydantic.Field(alias="SourceLookup")
    ]
    tracker_i_ds: typing_extensions.Annotated[
        typing.Dict[str, str], FieldMetadata(alias="TrackerIDs"), pydantic.Field(alias="TrackerIDs")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
