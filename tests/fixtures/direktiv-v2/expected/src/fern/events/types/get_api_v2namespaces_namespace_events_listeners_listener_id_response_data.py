

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetApiV2NamespacesNamespaceEventsListenersListenerIdResponseData(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The unique identifier of the event listener.
    """

    created_at: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="The timestamp indicating when the event listener was created."),
    ]
    """
    The timestamp indicating when the event listener was created.
    """

    updated_at: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(
            alias="updatedAt", description="The timestamp indicating when the event listener was last updated."
        ),
    ]
    """
    The timestamp indicating when the event listener was last updated.
    """

    namespace_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="namespaceID"),
        pydantic.Field(alias="namespaceID", description="The id of the namespace to which the event listener belongs."),
    ]
    """
    The id of the namespace to which the event listener belongs.
    """

    namespace: str = pydantic.Field()
    """
    The name of the namespace to which the event listener belongs.
    """

    listening_for_event_types: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="listeningForEventTypes"),
        pydantic.Field(
            alias="listeningForEventTypes", description="The types of events the listener is configured to listen for."
        ),
    ] = None
    """
    The types of events the listener is configured to listen for.
    """

    trigger_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="triggerType"),
        pydantic.Field(alias="triggerType", description="The type of trigger associated with the event listener."),
    ]
    """
    The type of trigger associated with the event listener.
    """

    trigger_workflow: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="triggerWorkflow"),
        pydantic.Field(alias="triggerWorkflow", description="The workflow triggered by the event listener."),
    ] = None
    """
    The workflow triggered by the event listener.
    """

    trigger_instance: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="triggerInstance"),
        pydantic.Field(alias="triggerInstance", description="The instance triggered by the event listener."),
    ] = None
    """
    The instance triggered by the event listener.
    """

    event_context_filters: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="eventContextFilters"),
        pydantic.Field(alias="eventContextFilters", description="Glob patterns associated with the event listener."),
    ] = None
    """
    Glob patterns associated with the event listener.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
