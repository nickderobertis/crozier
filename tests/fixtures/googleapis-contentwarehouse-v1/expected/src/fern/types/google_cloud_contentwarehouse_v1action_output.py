

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1action_output_action_state import (
    GoogleCloudContentwarehouseV1ActionOutputActionState,
)


class GoogleCloudContentwarehouseV1ActionOutput(UniversalBaseModel):
    """
    Represents the result of executing an action.
    """

    action_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="actionId"),
        pydantic.Field(alias="actionId", description="ID of the action."),
    ] = None
    """
    ID of the action.
    """

    action_state: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1ActionOutputActionState],
        FieldMetadata(alias="actionState"),
        pydantic.Field(alias="actionState", description="State of an action."),
    ] = None
    """
    State of an action.
    """

    output_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="outputMessage"),
        pydantic.Field(alias="outputMessage", description="Action execution output message."),
    ] = None
    """
    Action execution output message.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
