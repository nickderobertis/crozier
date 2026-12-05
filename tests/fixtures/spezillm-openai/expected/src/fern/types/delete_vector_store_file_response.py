

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .delete_vector_store_file_response_object import DeleteVectorStoreFileResponseObject


class DeleteVectorStoreFileResponse(UniversalBaseModel):
    id: str
    deleted: bool
    object: DeleteVectorStoreFileResponseObject

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
