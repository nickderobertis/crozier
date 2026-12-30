

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .communication_interface_ip_addresses import CommunicationInterfaceIpAddresses


class CommunicationInterface(UniversalBaseModel):
    ip_addresses: typing_extensions.Annotated[
        typing.Optional[typing.List[CommunicationInterfaceIpAddresses]],
        FieldMetadata(alias="ipAddresses"),
        pydantic.Field(alias="ipAddresses", description=""),
    ] = None
    """
    
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
