

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .interface_neighbor_local_interface_identity import InterfaceNeighborLocalInterfaceIdentity


class InterfaceNeighbor(UniversalBaseModel):
    local_interface: typing_extensions.Annotated[
        str, FieldMetadata(alias="localInterface"), pydantic.Field(alias="localInterface")
    ]
    local_interface_identity: typing_extensions.Annotated[
        typing.Optional[InterfaceNeighborLocalInterfaceIdentity],
        FieldMetadata(alias="localInterfaceIdentity"),
        pydantic.Field(alias="localInterfaceIdentity"),
    ] = None
    remote_sys_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="remoteSysName"), pydantic.Field(alias="remoteSysName")
    ] = None
    remote_chassis_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="remoteChassisId"), pydantic.Field(alias="remoteChassisId")
    ] = None
    remote_port_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="remotePortId"), pydantic.Field(alias="remotePortId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
