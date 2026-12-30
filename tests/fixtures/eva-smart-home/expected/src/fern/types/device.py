

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .device_attribute import DeviceAttribute


class Device(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    type: typing.Optional[str] = None
    display_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="displayType"), pydantic.Field(alias="displayType")
    ] = None
    online: typing.Optional[bool] = None
    attributes: typing.Optional[typing.List[DeviceAttribute]] = pydantic.Field(default=None)
    """
    Current live device attributes. These values are also the inputs used by the observed mood-value persistence sequence.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
