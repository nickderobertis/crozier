

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .host_item_direction import HostItemDirection
from .host_item_interface_identity import HostItemInterfaceIdentity


class HostItem(UniversalBaseModel):
    id: str
    host_id: typing_extensions.Annotated[str, FieldMetadata(alias="hostId"), pydantic.Field(alias="hostId")]
    name: str
    key: str
    last_value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastValue"), pydantic.Field(alias="lastValue")
    ] = None
    unit: typing.Optional[str] = None
    interface_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="interfaceName"), pydantic.Field(alias="interfaceName")
    ] = None
    interface_identity: typing_extensions.Annotated[
        typing.Optional[HostItemInterfaceIdentity],
        FieldMetadata(alias="interfaceIdentity"),
        pydantic.Field(alias="interfaceIdentity"),
    ] = None
    direction: typing.Optional[HostItemDirection] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
