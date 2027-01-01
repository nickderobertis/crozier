

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .memories_list_response_item_input_item import MemoriesListResponseItemInputItem


class MemoriesListResponseItem(UniversalBaseModel):
    id: str
    name: str
    input: typing.Optional[typing.List[MemoriesListResponseItemInputItem]] = None
    created_at: dt.datetime
    updated_at: dt.datetime
    owner: str
    immutable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the memory is immutable.
    """

    expiration_date: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time when the memory will expire. Format: YYYY-MM-DD
    """

    organization: str
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
