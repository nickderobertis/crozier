

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.document import Document
from ...types.search_result import SearchResult


class GetSearchDocumentsIdSimilarResponseData(UniversalBaseModel):
    source_document: typing_extensions.Annotated[
        typing.Optional[Document], FieldMetadata(alias="sourceDocument"), pydantic.Field(alias="sourceDocument")
    ] = None
    similar_documents: typing_extensions.Annotated[
        typing.Optional[typing.List[SearchResult]],
        FieldMetadata(alias="similarDocuments"),
        pydantic.Field(alias="similarDocuments"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
