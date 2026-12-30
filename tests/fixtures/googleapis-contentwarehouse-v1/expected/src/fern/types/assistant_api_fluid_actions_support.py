

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_fluid_actions_support_state_sync_method import AssistantApiFluidActionsSupportStateSyncMethod


class AssistantApiFluidActionsSupport(UniversalBaseModel):
    state_sync_method: typing_extensions.Annotated[
        typing.Optional[AssistantApiFluidActionsSupportStateSyncMethod],
        FieldMetadata(alias="stateSyncMethod"),
        pydantic.Field(
            alias="stateSyncMethod",
            description="Specifies the params proto that Fluid Actions uses to sync state with server.",
        ),
    ] = None
    """
    Specifies the params proto that Fluid Actions uses to sync state with server.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
