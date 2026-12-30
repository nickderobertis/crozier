

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_index_kind import ContextIndexKind
from .context_source_request import ContextSourceRequest
from .context_vector_request import ContextVectorRequest
from .jsonb_filter_path_request import JsonbFilterPathRequest


class CollectionCreateRequest(UniversalBaseModel):
    filter_columns: typing.Optional[typing.List[str]] = None
    index_kind: typing.Optional[ContextIndexKind] = None
    jsonb_filter_paths: typing.Optional[typing.List[JsonbFilterPathRequest]] = None
    max_search_limit: typing.Optional[int] = None
    name: str
    result_columns: typing.Optional[typing.List[str]] = None
    source: ContextSourceRequest
    text_column: typing.Optional[str] = None
    vector: ContextVectorRequest

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
