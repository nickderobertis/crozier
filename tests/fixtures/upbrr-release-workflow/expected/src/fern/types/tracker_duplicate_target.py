

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .hdr_facts import HdrFacts


class TrackerDuplicateTarget(UniversalBaseModel):
    category: typing.Optional[str] = None
    container: typing.Optional[str] = None
    date: typing.Optional[str] = None
    edition: typing.Optional[str] = None
    episode: typing.Optional[int] = None
    file_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="fileNames"), pydantic.Field(alias="fileNames")
    ] = None
    group: typing.Optional[str] = None
    hdr: HdrFacts
    names: typing.Optional[typing.List[str]] = None
    pack: bool
    provider: typing.Optional[str] = None
    region: typing.Optional[str] = None
    release_origin: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="releaseOrigin"), pydantic.Field(alias="releaseOrigin")
    ] = None
    repack: typing.Optional[str] = None
    resolution: typing.Optional[str] = None
    season: typing.Optional[int] = None
    size_bytes: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="sizeBytes"), pydantic.Field(alias="sizeBytes")
    ] = None
    source: typing.Optional[str] = None
    three_d: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="threeD"), pydantic.Field(alias="threeD")
    ] = None
    type: typing.Optional[str] = None
    video_codec: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="videoCodec"), pydantic.Field(alias="videoCodec")
    ] = None
    video_encode: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="videoEncode"), pydantic.Field(alias="videoEncode")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
