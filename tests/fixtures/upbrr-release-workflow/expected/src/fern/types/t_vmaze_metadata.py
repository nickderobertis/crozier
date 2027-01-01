

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TVmazeMetadata(UniversalBaseModel):
    average_runtime: typing_extensions.Annotated[
        int, FieldMetadata(alias="AverageRuntime"), pydantic.Field(alias="AverageRuntime")
    ]
    backdrop: typing_extensions.Annotated[str, FieldMetadata(alias="Backdrop"), pydantic.Field(alias="Backdrop")]
    backdrop_medium: typing_extensions.Annotated[
        str, FieldMetadata(alias="BackdropMedium"), pydantic.Field(alias="BackdropMedium")
    ]
    country: typing_extensions.Annotated[str, FieldMetadata(alias="Country"), pydantic.Field(alias="Country")]
    ended: typing_extensions.Annotated[str, FieldMetadata(alias="Ended"), pydantic.Field(alias="Ended")]
    genres: typing_extensions.Annotated[str, FieldMetadata(alias="Genres"), pydantic.Field(alias="Genres")]
    imdbid: typing_extensions.Annotated[int, FieldMetadata(alias="IMDBID"), pydantic.Field(alias="IMDBID")]
    language: typing_extensions.Annotated[str, FieldMetadata(alias="Language"), pydantic.Field(alias="Language")]
    name: typing_extensions.Annotated[str, FieldMetadata(alias="Name"), pydantic.Field(alias="Name")]
    network: typing_extensions.Annotated[str, FieldMetadata(alias="Network"), pydantic.Field(alias="Network")]
    network_country: typing_extensions.Annotated[
        str, FieldMetadata(alias="NetworkCountry"), pydantic.Field(alias="NetworkCountry")
    ]
    network_logo: typing_extensions.Annotated[
        str, FieldMetadata(alias="NetworkLogo"), pydantic.Field(alias="NetworkLogo")
    ]
    official_site: typing_extensions.Annotated[
        str, FieldMetadata(alias="OfficialSite"), pydantic.Field(alias="OfficialSite")
    ]
    poster: typing_extensions.Annotated[str, FieldMetadata(alias="Poster"), pydantic.Field(alias="Poster")]
    poster_medium: typing_extensions.Annotated[
        str, FieldMetadata(alias="PosterMedium"), pydantic.Field(alias="PosterMedium")
    ]
    premiered: typing_extensions.Annotated[str, FieldMetadata(alias="Premiered"), pydantic.Field(alias="Premiered")]
    rating: typing_extensions.Annotated[float, FieldMetadata(alias="Rating"), pydantic.Field(alias="Rating")]
    runtime: typing_extensions.Annotated[int, FieldMetadata(alias="Runtime"), pydantic.Field(alias="Runtime")]
    status: typing_extensions.Annotated[str, FieldMetadata(alias="Status"), pydantic.Field(alias="Status")]
    summary: typing_extensions.Annotated[str, FieldMetadata(alias="Summary"), pydantic.Field(alias="Summary")]
    tvdbid: typing_extensions.Annotated[int, FieldMetadata(alias="TVDBID"), pydantic.Field(alias="TVDBID")]
    t_vmaze_id: typing_extensions.Annotated[int, FieldMetadata(alias="TVmazeID"), pydantic.Field(alias="TVmazeID")]
    type: typing_extensions.Annotated[str, FieldMetadata(alias="Type"), pydantic.Field(alias="Type")]
    web_channel: typing_extensions.Annotated[str, FieldMetadata(alias="WebChannel"), pydantic.Field(alias="WebChannel")]
    web_country: typing_extensions.Annotated[str, FieldMetadata(alias="WebCountry"), pydantic.Field(alias="WebCountry")]
    web_logo: typing_extensions.Annotated[str, FieldMetadata(alias="WebLogo"), pydantic.Field(alias="WebLogo")]
    weight: typing_extensions.Annotated[int, FieldMetadata(alias="Weight"), pydantic.Field(alias="Weight")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
