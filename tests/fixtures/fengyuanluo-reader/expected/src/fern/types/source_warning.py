

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SourceWarning(UniversalBaseModel):
    source_id: typing_extensions.Annotated[str, FieldMetadata(alias="sourceId"), pydantic.Field(alias="sourceId")]
    book_source_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bookSourceUrl"), pydantic.Field(alias="bookSourceUrl")
    ] = None
    book_source_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bookSourceName"), pydantic.Field(alias="bookSourceName")
    ] = None
    code: str
    message: str
    trace_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="traceId"), pydantic.Field(alias="traceId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
