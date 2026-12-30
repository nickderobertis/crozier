

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrawlerTcpipInfo(UniversalBaseModel):
    """
    To keep track of fetch connection endpoints. Note: You can use trawler::SourceIP(info) or trawler::DestinationIP(info) (as well as HasSourceIP/HasDestinationIP) in basictypes.h instead of accessing the packed strings directly. This will return a proper IPAddress. Never use the fixed32 based Source/Destination-IP in new code as they will go away (only IPv4).
    """

    destination_ip_address_packed: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DestinationIPAddressPacked"),
        pydantic.Field(
            alias="DestinationIPAddressPacked",
            description="Address of the destination host. Extract with trawler::DestinationIP() or decode with PackedStringToIPAddress().",
        ),
    ] = None
    """
    Address of the destination host. Extract with trawler::DestinationIP() or decode with PackedStringToIPAddress().
    """

    destination_port: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="DestinationPort"), pydantic.Field(alias="DestinationPort")
    ] = None
    source_ip_address_packed: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="SourceIPAddressPacked"),
        pydantic.Field(
            alias="SourceIPAddressPacked",
            description="Source address of the crawl machine we originated the fetch from. Extract with trawler::SourceIP() or decode with PackedStringToIPAddress().",
        ),
    ] = None
    """
    Source address of the crawl machine we originated the fetch from. Extract with trawler::SourceIP() or decode with PackedStringToIPAddress().
    """

    source_port: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="SourcePort"), pydantic.Field(alias="SourcePort")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
