

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NodeInfo(UniversalBaseModel):
    """
    Workflow node metadata attached to an Event.
    """

    path: typing.Optional[str] = None
    output_for: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="outputFor"), pydantic.Field(alias="outputFor")
    ] = None
    message_as_output: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="messageAsOutput"), pydantic.Field(alias="messageAsOutput")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
