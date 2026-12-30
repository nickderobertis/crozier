

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ScienceCitationTranslatedAuthor(UniversalBaseModel):
    """
    translated author names. we usually get these for non-english papers which provide english title/author/abstract info
    """

    department: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Department"), pydantic.Field(alias="Department")
    ] = None
    email: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Email"), pydantic.Field(alias="Email")
    ] = None
    guess_order_type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="GuessOrderType"), pydantic.Field(alias="GuessOrderType")
    ] = None
    institution: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Institution"), pydantic.Field(alias="Institution")
    ] = None
    language: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Language"), pydantic.Field(alias="Language")
    ] = None
    last_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="LastName"), pydantic.Field(alias="LastName")
    ] = None
    other_names: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="OtherNames"), pydantic.Field(alias="OtherNames")
    ] = None
    source_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="SourceText"), pydantic.Field(alias="SourceText")
    ] = None
    type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
