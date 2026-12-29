

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ObservationSetsArrayDetails_SkaLow(UniversalBaseModel):
    """
    Array details specific to the telescope selected
    """

    array: typing.Literal["ska_low"] = "ska_low"
    subarray: str
    number_of_stations: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ObservationSetsArrayDetails_SkaMid(UniversalBaseModel):
    """
    Array details specific to the telescope selected
    """

    array: typing.Literal["ska_mid"] = "ska_mid"
    subarray: str
    weather: typing.Optional[int] = None
    number15antennas: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="number_15_antennas"), pydantic.Field(alias="number_15_antennas")
    ] = None
    number13antennas: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="number_13_antennas"), pydantic.Field(alias="number_13_antennas")
    ] = None
    number_sub_bands: typing.Optional[int] = None
    tapering: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ObservationSetsArrayDetails = typing_extensions.Annotated[
    typing.Union[ObservationSetsArrayDetails_SkaLow, ObservationSetsArrayDetails_SkaMid],
    pydantic.Field(discriminator="array"),
]
