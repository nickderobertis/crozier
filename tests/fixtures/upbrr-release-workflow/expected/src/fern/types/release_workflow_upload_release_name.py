

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReleaseWorkflowUploadReleaseName(UniversalBaseModel):
    category: typing.Optional[str] = None
    daily: typing.Optional[str] = None
    dual_audio: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="dualAudio"), pydantic.Field(alias="dualAudio")
    ] = None
    edition: typing.Optional[str] = None
    episode: typing.Optional[str] = None
    episode_title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="episodeTitle"), pydantic.Field(alias="episodeTitle")
    ] = None
    manual_year: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="manualYear"), pydantic.Field(alias="manualYear")
    ] = None
    no_aka: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="noAka"), pydantic.Field(alias="noAka")
    ] = None
    no_distributor: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="noDistributor"), pydantic.Field(alias="noDistributor")
    ] = None
    no_dual: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="noDual"), pydantic.Field(alias="noDual")
    ] = None
    no_dub: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="noDub"), pydantic.Field(alias="noDub")
    ] = None
    no_edition: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="noEdition"), pydantic.Field(alias="noEdition")
    ] = None
    no_episode_title: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="noEpisodeTitle"), pydantic.Field(alias="noEpisodeTitle")
    ] = None
    no_season: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="noSeason"), pydantic.Field(alias="noSeason")
    ] = None
    no_tag: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="noTag"), pydantic.Field(alias="noTag")
    ] = None
    no_year: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="noYear"), pydantic.Field(alias="noYear")
    ] = None
    region: typing.Optional[str] = None
    resolution: typing.Optional[str] = None
    season: typing.Optional[str] = None
    service: typing.Optional[str] = None
    source: typing.Optional[str] = None
    tag: typing.Optional[str] = None
    type: typing.Optional[str] = None
    use_season_episode: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="useSeasonEpisode"), pydantic.Field(alias="useSeasonEpisode")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
