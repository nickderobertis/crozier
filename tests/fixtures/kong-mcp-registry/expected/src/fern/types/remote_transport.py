

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .input import Input
from .key_value_input import KeyValueInput
from .remote_transport_type import RemoteTransportType


class RemoteTransport(UniversalBaseModel):
    """
    Transport protocol configuration for remote context - extends StreamableHttpTransport or SseTransport with variables
    """

    type: typing.Optional[RemoteTransportType] = pydantic.Field(default=None)
    """
    Transport type
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL template for the streamable-http transport. Variables in {curly_braces} are resolved based on context: In Package context, they reference argument valueHints, argument names, or environment variable names from the parent Package. In Remote context, they reference variables from the transport's 'variables' object. After variable substitution, this should produce a valid URI.
    """

    headers: typing.Optional[typing.List[KeyValueInput]] = pydantic.Field(default=None)
    """
    HTTP headers to include
    """

    variables: typing.Optional[typing.Dict[str, Input]] = pydantic.Field(default=None)
    """
    Configuration variables that can be referenced in URL template {curly_braces}. The key is the variable name, and the value defines the variable properties.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
