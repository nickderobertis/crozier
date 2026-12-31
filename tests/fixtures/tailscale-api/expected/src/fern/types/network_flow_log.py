

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .connection_counts import ConnectionCounts


class NetworkFlowLog(UniversalBaseModel):
    logged: typing.Optional[str] = pydantic.Field(default=None)
    """
    Timestamp of the flow log, in RFC 3339 format.
    """

    node_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nodeId"),
        pydantic.Field(alias="nodeId", description="Identifier of the node."),
    ] = None
    """
    Identifier of the node.
    """

    start: typing.Optional[str] = pydantic.Field(default=None)
    """
    Time at which flow started, in RFC 3339 format.
    """

    end: typing.Optional[str] = pydantic.Field(default=None)
    """
    Time at which flow ended, in RFC 3339 format.
    """

    virtual_traffic: typing_extensions.Annotated[
        typing.Optional[typing.List[ConnectionCounts]],
        FieldMetadata(alias="virtualTraffic"),
        pydantic.Field(alias="virtualTraffic"),
    ] = None
    subnet_traffic: typing_extensions.Annotated[
        typing.Optional[typing.List[ConnectionCounts]],
        FieldMetadata(alias="subnetTraffic"),
        pydantic.Field(alias="subnetTraffic"),
    ] = None
    exit_traffic: typing_extensions.Annotated[
        typing.Optional[typing.List[ConnectionCounts]],
        FieldMetadata(alias="exitTraffic"),
        pydantic.Field(alias="exitTraffic"),
    ] = None
    physical_traffic: typing_extensions.Annotated[
        typing.Optional[typing.List[ConnectionCounts]],
        FieldMetadata(alias="physicalTraffic"),
        pydantic.Field(alias="physicalTraffic"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
