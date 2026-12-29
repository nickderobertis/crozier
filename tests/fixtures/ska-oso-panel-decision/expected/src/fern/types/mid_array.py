

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MidArray(UniversalBaseModel):
    subarray: str = pydantic.Field()
    """
    Mid Sub Array
    """

    weather: typing.Optional[int] = pydantic.Field(default=None)
    """
    Amount of accepted rainfall in mm
    """

    number15antennas: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="number_15_antennas"),
        pydantic.Field(alias="number_15_antennas", description="Number of 15mm antennas to use in the observation"),
    ] = None
    """
    Number of 15mm antennas to use in the observation
    """

    number13antennas: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="number_13_antennas"),
        pydantic.Field(alias="number_13_antennas", description="Number of 13.5mm antennas to use in the observation"),
    ] = None
    """
    Number of 13.5mm antennas to use in the observation
    """

    number_sub_bands: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of Sub bands
    """

    tapering: typing.Optional[str] = pydantic.Field(default=None)
    """
    tapering
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
