

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FreebaseLatLong(UniversalBaseModel):
    """
    Represents a geopoint, which is one of the possible Value types.
    """

    lat_deg: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="latDeg"), pydantic.Field(alias="latDeg")
    ] = None
    long_deg: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="longDeg"), pydantic.Field(alias="longDeg")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
