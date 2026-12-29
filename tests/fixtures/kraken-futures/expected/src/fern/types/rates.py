

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Rates(UniversalBaseModel):
    funding_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="fundingRate"),
        pydantic.Field(alias="fundingRate", description="The absolute funding rate for the listed time period."),
    ] = None
    """
    The absolute funding rate for the listed time period.
    """

    relative_funding_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="relativeFundingRate"),
        pydantic.Field(
            alias="relativeFundingRate", description="The relative funding rate for the listed time period."
        ),
    ] = None
    """
    The relative funding rate for the listed time period.
    """

    timestamp: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time UTC of the one-hour period to which the funding rate applies.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
