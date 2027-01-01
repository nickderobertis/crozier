

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .configuration_audit_log_actor_type import ConfigurationAuditLogActorType


class ConfigurationAuditLogActor(UniversalBaseModel):
    """
    The person who caused the action related to this event.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID (user ID or node ID) of the actor.
    """

    type: typing.Optional[ConfigurationAuditLogActorType] = pydantic.Field(default=None)
    """
    The entity type of the actor.
    """

    login_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="loginName"),
        pydantic.Field(alias="loginName", description="The login name of the actor at time of the action."),
    ] = None
    """
    The login name of the actor at time of the action.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="The display name of the actor at time of the action."),
    ] = None
    """
    The display name of the actor at time of the action.
    """

    tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Indicates the tags owning a node. Its value is only set if `type` is `NODE`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
