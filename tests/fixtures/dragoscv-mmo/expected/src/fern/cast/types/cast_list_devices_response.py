

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.cast_device import CastDevice


class CastListDevicesResponse(UniversalBaseModel):
    devices: typing.List[CastDevice]
    ha_configured: typing_extensions.Annotated[
        bool, FieldMetadata(alias="haConfigured"), pydantic.Field(alias="haConfigured")
    ]
    errors: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
