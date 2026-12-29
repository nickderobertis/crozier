

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .v1model_item_response import V1ModelItemResponse
from .v1model_list_response_object import V1ModelListResponseObject


class V1ModelListResponse(UniversalBaseModel):
    object: typing.Optional[V1ModelListResponseObject] = None
    data: typing.List[V1ModelItemResponse]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
