

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .entity_input_entity_type import EntityInputEntityType


class EntityInput(UniversalBaseModel):
    """
    Input for specifying an entity.
    """

    entity_type: EntityInputEntityType = pydantic.Field()
    """
    The type of the entity
    """

    entity_id: str = pydantic.Field()
    """
    The unique identifier of the entity (memory_id)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
