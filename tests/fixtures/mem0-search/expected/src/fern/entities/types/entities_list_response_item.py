

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .entities_list_response_item_type import EntitiesListResponseItemType


class EntitiesListResponseItem(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier for the entity
    """

    name: str = pydantic.Field()
    """
    Name of the entity
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Timestamp of when the entity was created
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    Timestamp of when the entity was last updated
    """

    total_memories: int = pydantic.Field()
    """
    Total number of memories associated with the entity
    """

    owner: str = pydantic.Field()
    """
    Owner of the entity
    """

    organization: str = pydantic.Field()
    """
    Organization the entity belongs to
    """

    metadata: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Additional metadata associated with the entity
    """

    type: EntitiesListResponseItemType

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
