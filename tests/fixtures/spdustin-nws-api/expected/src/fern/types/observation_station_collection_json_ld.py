

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .json_ld_context import JsonLdContext
from .observation_station import ObservationStation
from .pagination_info import PaginationInfo


class ObservationStationCollectionJsonLd(UniversalBaseModel):
    context: typing_extensions.Annotated[
        typing.Optional[JsonLdContext], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ] = None
    graph: typing_extensions.Annotated[
        typing.Optional[typing.List[ObservationStation]], FieldMetadata(alias="@graph"), pydantic.Field(alias="@graph")
    ] = None
    observation_stations: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="observationStations"),
        pydantic.Field(alias="observationStations"),
    ] = None
    pagination: typing.Optional[PaginationInfo] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
