

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .device_focus_read_autofocus import DeviceFocusReadAutofocus


class DeviceFocusRead(UniversalBaseModel):
    autofocus: typing.Optional[DeviceFocusReadAutofocus] = None
    distance: typing.Optional[int] = None
    position: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
