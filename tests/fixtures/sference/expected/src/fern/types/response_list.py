

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .response_list_item import ResponseListItem
from .response_list_object import ResponseListObject


class ResponseList(UniversalBaseModel):
    object: typing.Optional[ResponseListObject] = None
    data: typing.List[ResponseListItem]
    has_more: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
