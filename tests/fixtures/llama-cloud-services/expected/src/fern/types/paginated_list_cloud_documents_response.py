

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cloud_document import CloudDocument


class PaginatedListCloudDocumentsResponse(UniversalBaseModel):
    documents: typing.List[CloudDocument] = pydantic.Field()
    """
    The documents to list
    """

    limit: int = pydantic.Field()
    """
    The limit of the documents
    """

    offset: int = pydantic.Field()
    """
    The offset of the documents
    """

    total_count: int = pydantic.Field()
    """
    The total number of documents
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
