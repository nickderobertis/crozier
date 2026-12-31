

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrackerPreview(UniversalBaseModel):
    category: typing_extensions.Annotated[str, FieldMetadata(alias="Category"), pydantic.Field(alias="Category")]
    description: typing_extensions.Annotated[
        str, FieldMetadata(alias="Description"), pydantic.Field(alias="Description")
    ]
    description_html: typing_extensions.Annotated[
        str, FieldMetadata(alias="DescriptionHTML"), pydantic.Field(alias="DescriptionHTML")
    ]
    filename: typing_extensions.Annotated[str, FieldMetadata(alias="Filename"), pydantic.Field(alias="Filename")]
    imdbid: typing_extensions.Annotated[int, FieldMetadata(alias="IMDBID"), pydantic.Field(alias="IMDBID")]
    image_ur_ls: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="ImageURLs"), pydantic.Field(alias="ImageURLs")
    ]
    info_hash: typing_extensions.Annotated[str, FieldMetadata(alias="InfoHash"), pydantic.Field(alias="InfoHash")]
    malid: typing_extensions.Annotated[int, FieldMetadata(alias="MALID"), pydantic.Field(alias="MALID")]
    matched: typing_extensions.Annotated[bool, FieldMetadata(alias="Matched"), pydantic.Field(alias="Matched")]
    tmdbid: typing_extensions.Annotated[int, FieldMetadata(alias="TMDBID"), pydantic.Field(alias="TMDBID")]
    tvdbid: typing_extensions.Annotated[int, FieldMetadata(alias="TVDBID"), pydantic.Field(alias="TVDBID")]
    torrent_url: typing_extensions.Annotated[str, FieldMetadata(alias="TorrentURL"), pydantic.Field(alias="TorrentURL")]
    tracker: typing_extensions.Annotated[str, FieldMetadata(alias="Tracker"), pydantic.Field(alias="Tracker")]
    tracker_id: typing_extensions.Annotated[str, FieldMetadata(alias="TrackerID"), pydantic.Field(alias="TrackerID")]
    updated_at: typing_extensions.Annotated[str, FieldMetadata(alias="UpdatedAt"), pydantic.Field(alias="UpdatedAt")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
