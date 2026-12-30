

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSettingsDeviceSettingsCrossSurfaceAvailability(UniversalBaseModel):
    last_known_client_locale: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastKnownClientLocale"),
        pydantic.Field(alias="lastKnownClientLocale", description="Last known locale of the client."),
    ] = None
    """
    Last known locale of the client.
    """

    last_params_write_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastParamsWriteTimestamp"),
        pydantic.Field(
            alias="lastParamsWriteTimestamp",
            description="This is the timestamp when the AssistantRequestParams (in ASSISTANT_SNAPSHOT corpus) were last written for this device.",
        ),
    ] = None
    """
    This is the timestamp when the AssistantRequestParams (in ASSISTANT_SNAPSHOT corpus) were last written for this device.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
