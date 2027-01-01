

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReleaseNameOverrides(UniversalBaseModel):
    category: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Category"), pydantic.Field(alias="Category")
    ] = None
    dual_audio: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="DualAudio"), pydantic.Field(alias="DualAudio")
    ] = None
    edition: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Edition"), pydantic.Field(alias="Edition")
    ] = None
    episode: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Episode"), pydantic.Field(alias="Episode")
    ] = None
    episode_title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="EpisodeTitle"), pydantic.Field(alias="EpisodeTitle")
    ] = None
    manual_date: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ManualDate"), pydantic.Field(alias="ManualDate")
    ] = None
    manual_year: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="ManualYear"), pydantic.Field(alias="ManualYear")
    ] = None
    no_aka: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="NoAKA"), pydantic.Field(alias="NoAKA")
    ] = None
    no_distributor: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="NoDistributor"), pydantic.Field(alias="NoDistributor")
    ] = None
    no_dual: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="NoDual"), pydantic.Field(alias="NoDual")
    ] = None
    no_dub: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="NoDub"), pydantic.Field(alias="NoDub")
    ] = None
    no_edition: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="NoEdition"), pydantic.Field(alias="NoEdition")
    ] = None
    no_episode_title: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="NoEpisodeTitle"), pydantic.Field(alias="NoEpisodeTitle")
    ] = None
    no_season: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="NoSeason"), pydantic.Field(alias="NoSeason")
    ] = None
    no_tag: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="NoTag"), pydantic.Field(alias="NoTag")
    ] = None
    no_year: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="NoYear"), pydantic.Field(alias="NoYear")
    ] = None
    region: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Region"), pydantic.Field(alias="Region")
    ] = None
    resolution: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Resolution"), pydantic.Field(alias="Resolution")
    ] = None
    season: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Season"), pydantic.Field(alias="Season")
    ] = None
    service: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Service"), pydantic.Field(alias="Service")
    ] = None
    source: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Source"), pydantic.Field(alias="Source")
    ] = None
    tag: typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias="Tag"), pydantic.Field(alias="Tag")] = (
        None
    )
    type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = None
    use_season_episode: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="UseSeasonEpisode"), pydantic.Field(alias="UseSeasonEpisode")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
