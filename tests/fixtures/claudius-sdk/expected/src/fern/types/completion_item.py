

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .completion_item_documentation import CompletionItemDocumentation
from .completion_item_text_edit import CompletionItemTextEdit


class CompletionItem(UniversalBaseModel):
    label: str
    kind: typing.Optional[float] = None
    detail: typing.Optional[str] = None
    documentation: typing.Optional[CompletionItemDocumentation] = None
    insert_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="insertText"), pydantic.Field(alias="insertText")
    ] = None
    insert_text_format: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="insertTextFormat"), pydantic.Field(alias="insertTextFormat")
    ] = None
    text_edit: typing_extensions.Annotated[
        typing.Optional[CompletionItemTextEdit], FieldMetadata(alias="textEdit"), pydantic.Field(alias="textEdit")
    ] = None
    sort_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sortText"), pydantic.Field(alias="sortText")
    ] = None
    filter_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="filterText"), pydantic.Field(alias="filterText")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
