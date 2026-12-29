

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_type import EventType
from .executing_user import ExecutingUser
from .metadata import Metadata


class Event(UniversalBaseModel):
    """
    Event model
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for this event
    """

    log_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="logKey"),
        pydantic.Field(alias="logKey", description="Unique identifier"),
    ] = None
    """
    Unique identifier
    """

    type: EventType
    sub_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="subType"),
        pydantic.Field(alias="subType", description="Event sub type"),
    ] = None
    """
    Event sub type
    """

    request_group_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="requestGroupId"),
        pydantic.Field(
            alias="requestGroupId", description="Request group id, groups events originating from the same operation"
        ),
    ] = None
    """
    Request group id, groups events originating from the same operation
    """

    executing_user: typing_extensions.Annotated[
        typing.Optional[ExecutingUser],
        FieldMetadata(alias="executingUser"),
        pydantic.Field(alias="executingUser", description="The user that executed the action that caused this event"),
    ] = None
    """
    The user that executed the action that caused this event
    """

    details: typing.Optional[str] = pydantic.Field(default=None)
    """
    Additional details about the event
    """

    municipality_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="municipalityId"),
        pydantic.Field(alias="municipalityId", description="Municipality ID"),
    ] = None
    """
    Municipality ID
    """

    message: str = pydantic.Field()
    """
    Event description
    """

    expires: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Date when event can be scheduled for delete. 'null' means never
    """

    owner: str = pydantic.Field()
    """
    Service that created event
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when the event was created
    """

    history_reference: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="historyReference"),
        pydantic.Field(
            alias="historyReference", description="Historical external reference to an immutable snapshot of data"
        ),
    ] = None
    """
    Historical external reference to an immutable snapshot of data
    """

    source_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceType"),
        pydantic.Field(alias="sourceType", description="Source which the event refers to"),
    ] = None
    """
    Source which the event refers to
    """

    metadata: typing.Optional[typing.List[Metadata]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
