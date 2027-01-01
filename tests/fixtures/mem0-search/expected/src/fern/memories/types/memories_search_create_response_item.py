

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MemoriesSearchCreateResponseItem(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier for the memory
    """

    memory: str = pydantic.Field()
    """
    The content of the memory
    """

    user_id: str = pydantic.Field()
    """
    The identifier of the user associated with this memory
    """

    metadata: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Additional metadata associated with the memory
    """

    categories: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Categories associated with the memory
    """

    immutable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the memory is immutable.
    """

    expiration_date: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time when the memory will expire. Format: YYYY-MM-DD
    """

    created_at: dt.datetime = pydantic.Field()
    """
    The timestamp when the memory was created
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    The timestamp when the memory was last updated
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
