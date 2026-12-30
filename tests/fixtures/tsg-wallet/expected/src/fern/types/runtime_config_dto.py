

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RuntimeConfigDto(UniversalBaseModel):
    gaia_x_support: typing_extensions.Annotated[
        bool, FieldMetadata(alias="gaiaXSupport"), pydantic.Field(alias="gaiaXSupport")
    ]
    title: str
    accept_unauthenticated_credential_requests: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="acceptUnauthenticatedCredentialRequests"),
        pydantic.Field(alias="acceptUnauthenticatedCredentialRequests"),
    ]
    issue_mobile_credentials: typing_extensions.Annotated[
        bool, FieldMetadata(alias="issueMobileCredentials"), pydantic.Field(alias="issueMobileCredentials")
    ]
    issue_debug_credentials: typing_extensions.Annotated[
        bool, FieldMetadata(alias="issueDebugCredentials"), pydantic.Field(alias="issueDebugCredentials")
    ]
    color: str
    dark_theme_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="darkThemeUrl"), pydantic.Field(alias="darkThemeUrl")
    ] = None
    light_theme_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lightThemeUrl"), pydantic.Field(alias="lightThemeUrl")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
