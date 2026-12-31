

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .port_list import PortList


class ComposeAppValidationErrorsPortsInUsePortsInUse(UniversalBaseModel):
    tcp: typing_extensions.Annotated[
        typing.Optional[PortList], FieldMetadata(alias="TCP"), pydantic.Field(alias="TCP")
    ] = None
    udp: typing_extensions.Annotated[
        typing.Optional[PortList], FieldMetadata(alias="UDP"), pydantic.Field(alias="UDP")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
