

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OtpSettingsResponse(UniversalBaseModel):
    otp_enabled: typing_extensions.Annotated[
        bool, FieldMetadata(alias="otpEnabled"), pydantic.Field(alias="otpEnabled")
    ]
    diagnostic_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="diagnosticCode"),
        pydantic.Field(
            alias="diagnosticCode", description="Present only for the legacy non-mobile fail-open fallback."
        ),
    ] = None
    """
    Present only for the legacy non-mobile fail-open fallback.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
