

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSupportedProtocolVersionMessageVersionPair(UniversalBaseModel):
    message_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="messageName"),
        pydantic.Field(
            alias="messageName",
            description='The full path of a message which should start from the package name. e.g. "assistant.api.core_types.Timer".',
        ),
    ] = None
    """
    The full path of a message which should start from the package name. e.g. "assistant.api.core_types.Timer".
    """

    version: typing.Optional[int] = pydantic.Field(default=None)
    """
    The supported version number.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
