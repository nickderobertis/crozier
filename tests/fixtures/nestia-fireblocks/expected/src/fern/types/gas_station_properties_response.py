

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .gas_station_configuration import GasStationConfiguration


class GasStationPropertiesResponse(UniversalBaseModel):
    balance: typing.Optional[typing.Dict[str, typing.Any]] = None
    configuration: typing.Optional[GasStationConfiguration] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
