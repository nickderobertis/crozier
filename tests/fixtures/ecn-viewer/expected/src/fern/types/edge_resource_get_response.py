

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .edge_resource_display import EdgeResourceDisplay
from .edge_resource_http_interface import EdgeResourceHttpInterface


class EdgeResourceGetResponse(UniversalBaseModel):
    id: typing.Optional[float] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    version: typing.Optional[str] = None
    interface_protocol: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="interfaceProtocol"), pydantic.Field(alias="interfaceProtocol")
    ] = None
    display: typing.Optional[EdgeResourceDisplay] = None
    interface: typing.Optional[EdgeResourceHttpInterface] = None
    custom: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
