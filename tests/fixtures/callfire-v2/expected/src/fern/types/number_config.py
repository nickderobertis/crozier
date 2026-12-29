

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .call_tracking_config import CallTrackingConfig
from .ivr_inbound_config import IvrInboundConfig
from .number_config_config_type import NumberConfigConfigType
from .text_inbound_config import TextInboundConfig


class NumberConfig(UniversalBaseModel):
    """
    Represents the configuration of a phone number purchased by user. You can configure number to accept inbound calls, play sounds to customer, make a transfer or setup an IVR script to interact with customer. See [CallFire IVR](https://www.callfire.com/products/ivr) for more info
    """

    call_tracking_config: typing_extensions.Annotated[
        typing.Optional[CallTrackingConfig],
        FieldMetadata(alias="callTrackingConfig"),
        pydantic.Field(alias="callTrackingConfig"),
    ] = None
    config_type: typing_extensions.Annotated[
        typing.Optional[NumberConfigConfigType],
        FieldMetadata(alias="configType"),
        pydantic.Field(alias="configType", description="A type of config. Available values: TRACKING, IVR"),
    ] = None
    """
    A type of config. Available values: TRACKING, IVR
    """

    ivr_inbound_config: typing_extensions.Annotated[
        typing.Optional[IvrInboundConfig],
        FieldMetadata(alias="ivrInboundConfig"),
        pydantic.Field(alias="ivrInboundConfig"),
    ] = None
    number: typing.Optional[str] = pydantic.Field(default=None)
    """
    Phone number in E.164 format (11-digit). Example: 12132000384
    """

    text_inbound_config: typing_extensions.Annotated[
        typing.Optional[TextInboundConfig],
        FieldMetadata(alias="textInboundConfig"),
        pydantic.Field(alias="textInboundConfig"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
