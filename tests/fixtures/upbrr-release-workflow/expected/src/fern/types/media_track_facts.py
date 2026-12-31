

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .fact_provenance import FactProvenance
from .media_track_kind import MediaTrackKind


class MediaTrackFacts(UniversalBaseModel):
    commentary: typing_extensions.Annotated[bool, FieldMetadata(alias="Commentary"), pydantic.Field(alias="Commentary")]
    default: typing_extensions.Annotated[bool, FieldMetadata(alias="Default"), pydantic.Field(alias="Default")]
    detected_languages: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="DetectedLanguages"), pydantic.Field(alias="DetectedLanguages")
    ]
    id: typing_extensions.Annotated[str, FieldMetadata(alias="ID"), pydantic.Field(alias="ID")]
    kind: typing_extensions.Annotated[MediaTrackKind, FieldMetadata(alias="Kind"), pydantic.Field(alias="Kind")]
    language_provenance: typing_extensions.Annotated[
        FactProvenance, FieldMetadata(alias="LanguageProvenance"), pydantic.Field(alias="LanguageProvenance")
    ]
    languages: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="Languages"), pydantic.Field(alias="Languages")
    ]
    manifest_fingerprint: typing_extensions.Annotated[
        str, FieldMetadata(alias="ManifestFingerprint"), pydantic.Field(alias="ManifestFingerprint")
    ]
    native_id: typing_extensions.Annotated[str, FieldMetadata(alias="NativeID"), pydantic.Field(alias="NativeID")]
    ordinal: typing_extensions.Annotated[int, FieldMetadata(alias="Ordinal"), pydantic.Field(alias="Ordinal")]
    resource_id: typing_extensions.Annotated[str, FieldMetadata(alias="ResourceID"), pydantic.Field(alias="ResourceID")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
