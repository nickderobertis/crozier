

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantLogsMediaCapabilities(UniversalBaseModel):
    can_receive_remote_action: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canReceiveRemoteAction"),
        pydantic.Field(alias="canReceiveRemoteAction"),
    ] = None
    has_screen: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hasScreen"), pydantic.Field(alias="hasScreen")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
