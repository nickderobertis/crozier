

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ImdbEditionDetail(UniversalBaseModel):
    attributes: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="Attributes"), pydantic.Field(alias="Attributes")
    ]
    display_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="DisplayName"), pydantic.Field(alias="DisplayName")
    ]
    minutes: typing_extensions.Annotated[int, FieldMetadata(alias="Minutes"), pydantic.Field(alias="Minutes")]
    seconds: typing_extensions.Annotated[int, FieldMetadata(alias="Seconds"), pydantic.Field(alias="Seconds")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
