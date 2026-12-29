

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Aperture(UniversalBaseModel):
    """
    Aperture specifies how the aperture of a subarray beam should be
    configured.

    :param station_id: ID of station
    :param substation_id: ID of sub station
    :param weighting_key: weighting key value
    """

    station_id: int
    substation_id: int
    weighting_key: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
