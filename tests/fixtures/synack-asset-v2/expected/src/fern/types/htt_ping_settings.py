

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htt_ping_settings_headers import HttPingSettingsHeaders


class HttPingSettings(UniversalBaseModel):
    """
    HTTPingSettings represents custom settings for webapp reachability checks. All fields are optional.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL to perform the check. If not defined, webapp main URL will be used.
    """

    insecure: typing.Optional[bool] = pydantic.Field(default=None)
    """
    When set to `true`, bypasses SSL/TLS checks.
    """

    response_header_timeout: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="responseHeaderTimeout"),
        pydantic.Field(
            alias="responseHeaderTimeout", description="Max time waiting for the HTTP response header, in seconds."
        ),
    ] = None
    """
    Max time waiting for the HTTP response header, in seconds.
    """

    timeout: typing.Optional[int] = pydantic.Field(default=None)
    """
    Max time waiting for the whole HTTP response, in seconds.
    """

    follow_redirects: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="followRedirects"),
        pydantic.Field(
            alias="followRedirects",
            description="When set to `false`, redirects are not followed and the last server response returned.",
        ),
    ] = None
    """
    When set to `false`, redirects are not followed and the last server response returned.
    """

    method: typing.Optional[str] = pydantic.Field(default=None)
    """
    HTTP method to use.
    """

    headers: typing.Optional[HttPingSettingsHeaders] = pydantic.Field(default=None)
    """
    Custom HTTP headers to send. It must be a string-to-string map.
    """

    body: typing.Optional[str] = pydantic.Field(default=None)
    """
    HTTP request entity to send.
    """

    valid_codes: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="validCodes"),
        pydantic.Field(
            alias="validCodes",
            description="List of response status codes considered as valid. When defined, ping will be considered succeeded only when response status code exists in this list. Mutually exclusive with InvalidCodes.",
        ),
    ] = None
    """
    List of response status codes considered as valid. When defined, ping will be considered succeeded only when response status code exists in this list. Mutually exclusive with InvalidCodes.
    """

    invalid_codes: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="invalidCodes"),
        pydantic.Field(
            alias="invalidCodes",
            description="List of response status codes considered as invalid When defined, ping will be considered succeeded only when response status code does not exist in this list. Mutually exclusive with ValidCodes.",
        ),
    ] = None
    """
    List of response status codes considered as invalid When defined, ping will be considered succeeded only when response status code does not exist in this list. Mutually exclusive with ValidCodes.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
