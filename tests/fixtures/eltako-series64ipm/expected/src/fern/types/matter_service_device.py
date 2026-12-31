

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .matter_config import MatterConfig
from .service_device import ServiceDevice


class MatterServiceDevice(ServiceDevice):
    """
    Matter service device
    """

    config: typing.Optional[MatterConfig] = None
    endpoint_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="endpointId"),
        pydantic.Field(
            alias="endpointId",
            description="Represents the matter endpoint ID (part of the address within the matter network) In this case this represents the primary endpoint Id of a potentially composed device (device spread over multiple endpoints).",
        ),
    ] = None
    """
    Represents the matter endpoint ID (part of the address within the matter network) In this case this represents the primary endpoint Id of a potentially composed device (device spread over multiple endpoints).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
