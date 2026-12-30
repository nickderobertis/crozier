

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TriggerEventPayloadSeed(UniversalBaseModel):
    """
    Entity seed for graph hydration. Required for events that have an entity_graph defined.
    Specifies which entity to start graph traversal from.
    """

    entity_id: str = pydantic.Field()
    """
    Entity ID to seed the graph hydration
    """

    node_id: str = pydantic.Field()
    """
    Node ID from the event's entity_graph definition that matches
    the seed entity. Must be a valid node in the event's graph.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
