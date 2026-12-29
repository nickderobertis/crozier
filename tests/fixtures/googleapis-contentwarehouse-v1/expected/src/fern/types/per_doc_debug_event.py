

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PerDocDebugEvent(UniversalBaseModel):
    """
    Free form debug information from various components.
    """

    message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Message"),
        pydantic.Field(alias="Message", description="depends on the source"),
    ] = None
    """
    depends on the source
    """

    source: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Source"),
        pydantic.Field(alias="Source", description="source tag, helps interpret value/message"),
    ] = None
    """
    source tag, helps interpret value/message
    """

    timestamp: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Timestamp"),
        pydantic.Field(alias="Timestamp", description="seconds since the epoch"),
    ] = None
    """
    seconds since the epoch
    """

    value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Value"),
        pydantic.Field(alias="Value", description="depends on the source"),
    ] = None
    """
    depends on the source
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
