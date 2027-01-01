

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .connection_counts_proto import ConnectionCountsProto


class ConnectionCounts(UniversalBaseModel):
    proto: typing.Optional[ConnectionCountsProto] = pydantic.Field(default=None)
    """
    IP protocol name (or number if no name used).
    """

    src: typing.Optional[str] = pydantic.Field(default=None)
    """
    Source addr:port.
    """

    dst: typing.Optional[str] = pydantic.Field(default=None)
    """
    Destination addr:port.
    """

    tx_pkts: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="txPkts"),
        pydantic.Field(alias="txPkts", description="Number of packets sent."),
    ] = None
    """
    Number of packets sent.
    """

    tx_bytes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="txBytes"),
        pydantic.Field(alias="txBytes", description="Number of bytes sent."),
    ] = None
    """
    Number of bytes sent.
    """

    rx_pkts: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="rxPkts"),
        pydantic.Field(alias="rxPkts", description="Number of packets received."),
    ] = None
    """
    Number of packets received.
    """

    rx_bytes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="rxBytes"),
        pydantic.Field(alias="rxBytes", description="Number of bytes received."),
    ] = None
    """
    Number of bytes received.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
