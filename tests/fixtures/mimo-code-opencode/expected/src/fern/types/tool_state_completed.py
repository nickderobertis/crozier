

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .file_part import FilePart
from .tool_state_completed_time import ToolStateCompletedTime


class ToolStateCompleted(UniversalBaseModel):
    input: typing.Dict[str, typing.Any]
    output: str
    provider_output: typing_extensions.Annotated[
        typing.Optional[typing.Any], FieldMetadata(alias="providerOutput"), pydantic.Field(alias="providerOutput")
    ] = None
    provider_metadata: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="providerMetadata"),
        pydantic.Field(alias="providerMetadata"),
    ] = None
    title: str
    metadata: typing.Dict[str, typing.Any]
    time: ToolStateCompletedTime
    attachments: typing.Optional[typing.List[FilePart]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
