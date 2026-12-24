

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .qa_response_sources_item import QaResponseSourcesItem


class QaResponse(UniversalBaseModel):
    answer: typing.Optional[str] = None
    sources: typing.Optional[typing.List[QaResponseSourcesItem]] = None
    generated_queries: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="generatedQueries"),
        pydantic.Field(alias="generatedQueries"),
    ] = None
    context_used: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="contextUsed"), pydantic.Field(alias="contextUsed")
    ] = None
    retrieved_context: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="retrievedContext"),
        pydantic.Field(alias="retrievedContext"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
