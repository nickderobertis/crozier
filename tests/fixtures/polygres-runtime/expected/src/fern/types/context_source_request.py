

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_source_mode import ContextSourceMode
from .context_source_request_source_key_column import ContextSourceRequestSourceKeyColumn


class ContextSourceRequest(UniversalBaseModel):
    content_column: typing.Optional[str] = None
    metadata_column: typing.Optional[str] = None
    mode: ContextSourceMode
    schema_name: str
    source_key_column: typing.Optional[ContextSourceRequestSourceKeyColumn] = None
    table_name: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
