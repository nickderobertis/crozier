

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Region(UniversalBaseModel):
    """
    Every local number associated with a region. You can query regions to use them in subsequent purchase requests
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    A city of a region
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    A country of a region
    """

    latitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    A latitude of a region
    """

    longitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    A longitude of a region
    """

    prefix: typing.Optional[str] = pydantic.Field(default=None)
    """
    A country prefix of a region. 4-7 digit
    """

    state: typing.Optional[str] = pydantic.Field(default=None)
    """
    A two-letter state code of region
    """

    time_zone: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timeZone"),
        pydantic.Field(alias="timeZone", description="A timezone of a region"),
    ] = None
    """
    A timezone of a region
    """

    zipcode: typing.Optional[str] = pydantic.Field(default=None)
    """
    A five-digit zip code of a region
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
