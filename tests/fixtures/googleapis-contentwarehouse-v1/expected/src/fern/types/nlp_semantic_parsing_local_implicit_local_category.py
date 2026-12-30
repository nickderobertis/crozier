

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingLocalImplicitLocalCategory(UniversalBaseModel):
    """
    Flags indiciating the specific implicit intent, e.g. dining, travel, etc. Next ID = 13
    """

    airport: typing.Optional[bool] = None
    bank: typing.Optional[bool] = None
    charging_station: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="chargingStation"), pydantic.Field(alias="chargingStation")
    ] = None
    gas_station: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="gasStation"), pydantic.Field(alias="gasStation")
    ] = None
    gym: typing.Optional[bool] = None
    hair_salon: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hairSalon"), pydantic.Field(alias="hairSalon")
    ] = None
    hospital: typing.Optional[bool] = None
    hotel: typing.Optional[bool] = None
    laundromat: typing.Optional[bool] = None
    movie_theater: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="movieTheater"), pydantic.Field(alias="movieTheater")
    ] = None
    post_office: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="postOffice"), pydantic.Field(alias="postOffice")
    ] = None
    spa: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
