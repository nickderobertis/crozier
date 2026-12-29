

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .client_settings_log_level import ClientSettingsLogLevel


class ClientSettings(UniversalBaseModel):
    log_level: typing_extensions.Annotated[
        typing.Optional[ClientSettingsLogLevel],
        FieldMetadata(alias="logLevel"),
        pydantic.Field(alias="logLevel", description="The current log level for the client"),
    ] = None
    """
    The current log level for the client
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
