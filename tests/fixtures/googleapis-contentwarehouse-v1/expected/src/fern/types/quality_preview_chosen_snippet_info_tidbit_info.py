

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityPreviewChosenSnippetInfoTidbitInfo(UniversalBaseModel):
    """
    Information to identify tidbits.
    """

    section_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sectionName"),
        pydantic.Field(alias="sectionName", description="Section name of current snippet."),
    ] = None
    """
    Section name of current snippet.
    """

    separator: typing.Optional[str] = pydantic.Field(default=None)
    """
    Separator to put before this tidbit.
    """

    tidbit_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tidbitText"),
        pydantic.Field(alias="tidbitText", description="Tidbit text for validation."),
    ] = None
    """
    Tidbit text for validation.
    """

    token_begin: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tokenBegin"),
        pydantic.Field(alias="tokenBegin", description="Tidbit token range in the section."),
    ] = None
    """
    Tidbit token range in the section.
    """

    token_end: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tokenEnd"), pydantic.Field(alias="tokenEnd")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
