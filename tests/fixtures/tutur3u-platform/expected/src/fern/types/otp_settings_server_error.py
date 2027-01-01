

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .otp_settings_server_error_error import OtpSettingsServerErrorError


class OtpSettingsServerError(UniversalBaseModel):
    diagnostic_code: typing_extensions.Annotated[
        str, FieldMetadata(alias="diagnosticCode"), pydantic.Field(alias="diagnosticCode")
    ]
    error: OtpSettingsServerErrorError

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
