

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .response_list_item_object import ResponseListItemObject
from .response_list_item_status import ResponseListItemStatus


class ResponseListItem(UniversalBaseModel):
    id: str
    object: typing.Optional[ResponseListItemObject] = None
    created_at: int
    model: str
    status: ResponseListItemStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
