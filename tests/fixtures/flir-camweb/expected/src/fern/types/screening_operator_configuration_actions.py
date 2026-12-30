

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ScreeningOperatorConfigurationActions(UniversalBaseModel):
    disable_nuc: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="disableNuc"), pydantic.Field(alias="disableNuc")
    ] = None
    enable_overlay: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="enableOverlay"), pydantic.Field(alias="enableOverlay")
    ] = None
    mail_image: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="mailImage"), pydantic.Field(alias="mailImage")
    ] = None
    mail_movie: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="mailMovie"), pydantic.Field(alias="mailMovie")
    ] = None
    mail_result: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="mailResult"), pydantic.Field(alias="mailResult")
    ] = None
    pulse_time: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="pulseTime"), pydantic.Field(alias="pulseTime")
    ] = None
    send_image: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="sendImage"), pydantic.Field(alias="sendImage")
    ] = None
    send_movie: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="sendMovie"), pydantic.Field(alias="sendMovie")
    ] = None
    output: typing.Optional[float] = None
    store_image: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="storeImage"), pydantic.Field(alias="storeImage")
    ] = None
    store_movie: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="storeMovie"), pydantic.Field(alias="storeMovie")
    ] = None
    audio_beep: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="audioBeep"), pydantic.Field(alias="audioBeep")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
