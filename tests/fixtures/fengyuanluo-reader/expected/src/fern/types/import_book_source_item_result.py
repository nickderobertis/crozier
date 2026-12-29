

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .error import Error
from .import_book_source_item_result_status import ImportBookSourceItemResultStatus


class ImportBookSourceItemResult(UniversalBaseModel):
    source_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceId"), pydantic.Field(alias="sourceId")
    ] = None
    book_source_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bookSourceUrl"), pydantic.Field(alias="bookSourceUrl")
    ] = None
    book_source_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bookSourceName"), pydantic.Field(alias="bookSourceName")
    ] = None
    status: ImportBookSourceItemResultStatus
    error: typing.Optional[Error] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
