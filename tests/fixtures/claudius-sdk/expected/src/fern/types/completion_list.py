

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .completion_item import CompletionItem


class CompletionList(UniversalBaseModel):
    is_incomplete: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isIncomplete"), pydantic.Field(alias="isIncomplete")
    ]
    items: typing.List[CompletionItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
