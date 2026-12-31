

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.device_info import DeviceInfo


class DevicesIdGetResponse(UniversalBaseModel):
    device_info: typing_extensions.Annotated[
        typing.Optional[DeviceInfo], FieldMetadata(alias="DeviceInfo"), pydantic.Field(alias="DeviceInfo")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
