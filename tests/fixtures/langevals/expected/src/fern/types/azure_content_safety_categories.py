

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AzureContentSafetyCategories(UniversalBaseModel):
    hate: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="Hate"), pydantic.Field(alias="Hate")
    ] = None
    self_harm: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="SelfHarm"), pydantic.Field(alias="SelfHarm")
    ] = None
    sexual: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="Sexual"), pydantic.Field(alias="Sexual")
    ] = None
    violence: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="Violence"), pydantic.Field(alias="Violence")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
