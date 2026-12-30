

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .switch_model_port_speeds import SwitchModelPortSpeeds


class SwitchModelPort(UniversalBaseModel):
    """
    A port in a switch - this demonstrates a list within a list. Each port has a description
    and a display-name (single)
    """

    cage_number: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="cage-number"),
        pydantic.Field(alias="cage-number", description="identifier of the cage - physical port on switch"),
    ]
    """
    identifier of the cage - physical port on switch
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    long description field
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="display-name"),
        pydantic.Field(alias="display-name", description="display name to use in GUI or CLI"),
    ] = None
    """
    display name to use in GUI or CLI
    """

    max_channel: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="max-channel"),
        pydantic.Field(
            alias="max-channel",
            description="A splitter can divide the port in to channels.\nThe default value 0 indicates the port is not channelizable",
        ),
    ] = None
    """
    A splitter can divide the port in to channels.
    The default value 0 indicates the port is not channelizable
    """

    speeds: typing.Optional[SwitchModelPortSpeeds] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
