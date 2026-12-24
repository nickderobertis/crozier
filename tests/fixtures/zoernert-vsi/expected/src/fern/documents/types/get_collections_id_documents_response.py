

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.document import Document
from .get_collections_id_documents_response_pagination import GetCollectionsIdDocumentsResponsePagination


class GetCollectionsIdDocumentsResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    data: typing.Optional[typing.List[Document]] = None
    pagination: typing.Optional[GetCollectionsIdDocumentsResponsePagination] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
