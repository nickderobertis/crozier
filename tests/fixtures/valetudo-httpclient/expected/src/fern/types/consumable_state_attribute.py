

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .consumable_state_attribute_remaining import ConsumableStateAttributeRemaining


class ConsumableStateAttribute(UniversalBaseModel):
    class_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="__class"), pydantic.Field(alias="__class")
    ] = None
    meta_data: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]], FieldMetadata(alias="metaData"), pydantic.Field(alias="metaData")
    ] = None
    type: typing.Optional[str] = None
    sub_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="subType"), pydantic.Field(alias="subType")
    ] = None
    remaining: typing.Optional[ConsumableStateAttributeRemaining] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
