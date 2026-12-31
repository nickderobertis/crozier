

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.item_list import ItemList
from ...types.response_envelope import ResponseEnvelope


class GetItemListsResponse(ResponseEnvelope):
    results: typing.Optional[typing.List[ItemList]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
