

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_jwn_capabilities_supported_compression_mode_item import (
    AssistantApiJwnCapabilitiesSupportedCompressionModeItem,
)


class AssistantApiJwnCapabilities(UniversalBaseModel):
    """
    These capabilities are used to determine the jwn libraries and their versions that are present on the client.
    """

    libraries_version_map: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="librariesVersionMap"),
        pydantic.Field(
            alias="librariesVersionMap",
            description="The name and version of the jwn libraries currently stored on the client. These are the same that the server communicated when the library was first sent down.",
        ),
    ] = None
    """
    The name and version of the jwn libraries currently stored on the client. These are the same that the server communicated when the library was first sent down.
    """

    supported_compression_mode: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiJwnCapabilitiesSupportedCompressionModeItem]],
        FieldMetadata(alias="supportedCompressionMode"),
        pydantic.Field(
            alias="supportedCompressionMode",
            description="Compression algorithms supported on the client. Server can choose one of these to compress WhatsNext Javascript programs and libraries.",
        ),
    ] = None
    """
    Compression algorithms supported on the client. Server can choose one of these to compress WhatsNext Javascript programs and libraries.
    """

    supports_jwn: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsJwn"),
        pydantic.Field(alias="supportsJwn", description="Whether the client supports running jwn code."),
    ] = None
    """
    Whether the client supports running jwn code.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
