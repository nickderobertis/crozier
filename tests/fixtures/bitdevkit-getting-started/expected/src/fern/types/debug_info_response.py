

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dev_client_debug_info import DevClientDebugInfo
from .endpoint_debug_info import EndpointDebugInfo
from .user_debug_info import UserDebugInfo


class DebugInfoResponse(UniversalBaseModel):
    token_issuer: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tokenIssuer"), pydantic.Field(alias="tokenIssuer")
    ] = None
    token_provider: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tokenProvider"), pydantic.Field(alias="tokenProvider")
    ] = None
    configured_clients: typing_extensions.Annotated[
        typing.Optional[typing.List[DevClientDebugInfo]],
        FieldMetadata(alias="configuredClients"),
        pydantic.Field(alias="configuredClients"),
    ] = None
    configured_users: typing_extensions.Annotated[
        typing.Optional[typing.List[UserDebugInfo]],
        FieldMetadata(alias="configuredUsers"),
        pydantic.Field(alias="configuredUsers"),
    ] = None
    endpoints: typing.Optional[EndpointDebugInfo] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
