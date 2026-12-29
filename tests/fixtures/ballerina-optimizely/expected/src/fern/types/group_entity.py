

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .group_entity_kind import GroupEntityKind


class GroupEntity(UniversalBaseModel):
    id: int = pydantic.Field()
    """
    The unique identifier for the Group Entity
    """

    kind: GroupEntityKind = pydantic.Field()
    """
    The kind of the Group Entity
    """

    weight: int = pydantic.Field()
    """
    The weight of the Group Entity. The weight is a value between 0 and 10000. An entity with weight 5000 will receive 50% of this group's traffic
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
