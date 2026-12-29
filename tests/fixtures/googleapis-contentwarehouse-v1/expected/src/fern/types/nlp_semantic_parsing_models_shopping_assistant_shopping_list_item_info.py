

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsShoppingAssistantShoppingListItemInfo(UniversalBaseModel):
    item_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="itemId"), pydantic.Field(alias="itemId")
    ] = None
    list_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="listId"), pydantic.Field(alias="listId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
