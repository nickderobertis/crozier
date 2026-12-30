

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .stream_list_item_response_status import StreamListItemResponseStatus
from .stream_list_item_response_window import StreamListItemResponseWindow


class StreamListItemResponse(UniversalBaseModel):
    id: str
    name: str
    window: StreamListItemResponseWindow
    status: StreamListItemResponseStatus
    created_at: str
    updated_at: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
