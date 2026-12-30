

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .graph_node_cardinality import GraphNodeCardinality


class GraphNode(UniversalBaseModel):
    """
    A node in the entity graph
    """

    id: str = pydantic.Field()
    """
    Unique identifier for this node in the graph definition
    """

    schema_: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="schema"),
        pydantic.Field(alias="schema", description="Entity schema slug for this node"),
    ]
    """
    Entity schema slug for this node
    """

    cardinality: typing.Optional[GraphNodeCardinality] = pydantic.Field(default=None)
    """
    Cardinality for this node when hydrated:
    - "one": Node can only contain one entity, returns single Entity object
    - "many": Node can contain multiple entities, returns array of Entity objects
    If not specified, defaults to "many" (returns array)
    """

    fields: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Optional array of field names to include in the hydrated entity response for this node.
    When specified, only the requested fields plus required internal fields (_id, _schema, _org) will be returned.
    Only applies when hydrate=true.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
