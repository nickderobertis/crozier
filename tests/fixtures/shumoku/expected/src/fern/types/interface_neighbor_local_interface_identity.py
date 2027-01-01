

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class InterfaceNeighborLocalInterfaceIdentity(UniversalBaseModel):
    mgmt_ip: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mgmtIp"), pydantic.Field(alias="mgmtIp")
    ] = None
    chassis_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="chassisId"), pydantic.Field(alias="chassisId")
    ] = None
    sys_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sysName"), pydantic.Field(alias="sysName")
    ] = None
    if_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="ifIndex"), pydantic.Field(alias="ifIndex")
    ] = None
    if_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ifName"), pydantic.Field(alias="ifName")
    ] = None
    mac: typing.Optional[str] = None
    vendor_ids: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]], FieldMetadata(alias="vendorIds"), pydantic.Field(alias="vendorIds")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
