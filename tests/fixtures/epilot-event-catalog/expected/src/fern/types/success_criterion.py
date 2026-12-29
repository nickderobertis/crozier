

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SuccessCriterion(UniversalBaseModel):
    """
    A single org-defined success criterion: an entity attribute that must be captured
    for this event's change request to be considered complete.

    Identity is the entity schema plus the attribute name — mirroring the
    EntityOperationTrigger `schema`/`attribute` vocabulary. On write (PATCH), both
    `attribute` and `entity_schema` are required and `entity_schema` must match the
    `schema` of a node in the event's `entity_graph` (else the request is rejected) —
    this prevents unsatisfiable criteria. The criteria themselves are advisory and are
    never enforced when an event is triggered or published.
    """

    entity_schema: str = pydantic.Field()
    """
    Entity schema slug the attribute belongs to (matches a node schema in the event's entity_graph).
    """

    attribute: str = pydantic.Field()
    """
    Attribute name on the entity schema.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
