

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch import Batch
from .list_batches_response_object import ListBatchesResponseObject


class ListBatchesResponse(UniversalBaseModel):
    data: typing.List[Batch]
    first_id: typing.Optional[str] = None
    last_id: typing.Optional[str] = None
    has_more: bool
    object: ListBatchesResponseObject

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
