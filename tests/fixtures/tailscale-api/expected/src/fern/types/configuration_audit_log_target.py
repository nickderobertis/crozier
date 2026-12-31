

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .configuration_audit_log_target_property import ConfigurationAuditLogTargetProperty
from .configuration_audit_log_target_type import ConfigurationAuditLogTargetType


class ConfigurationAuditLogTarget(UniversalBaseModel):
    """
    The object of this event's action.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique ID (user id, tailnet SID, or node id) of the target.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the entity at time of the action.
    """

    type: typing.Optional[ConfigurationAuditLogTargetType] = pydantic.Field(default=None)
    """
    The entity type of Target.
    """

    is_ephemeral: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isEphemeral"),
        pydantic.Field(
            alias="isEphemeral",
            description="Indicates whether the target is ephemeral. Its value should only be set if `type` is `NODE``.",
        ),
    ] = None
    """
    Indicates whether the target is ephemeral. Its value should only be set if `type` is `NODE``.
    """

    property: typing.Optional[ConfigurationAuditLogTargetProperty] = pydantic.Field(default=None)
    """
    The property name on this target which was updated by the event. When empty, the event didn't update any fields on this target.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
