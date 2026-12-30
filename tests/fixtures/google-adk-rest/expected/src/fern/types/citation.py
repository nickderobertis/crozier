

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_type_date import GoogleTypeDate


class Citation(UniversalBaseModel):
    """
    A citation for a piece of generatedcontent.

    This data type is not supported in Gemini API.
    """

    end_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="endIndex"),
        pydantic.Field(alias="endIndex", description="Output only. The end index of the citation in the content."),
    ] = None
    """
    Output only. The end index of the citation in the content.
    """

    license: typing.Optional[str] = pydantic.Field(default=None)
    """
    Output only. The license of the source of the citation.
    """

    publication_date: typing_extensions.Annotated[
        typing.Optional[GoogleTypeDate],
        FieldMetadata(alias="publicationDate"),
        pydantic.Field(
            alias="publicationDate", description="Output only. The publication date of the source of the citation."
        ),
    ] = None
    """
    Output only. The publication date of the source of the citation.
    """

    start_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startIndex"),
        pydantic.Field(alias="startIndex", description="Output only. The start index of the citation in the content."),
    ] = None
    """
    Output only. The start index of the citation in the content.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Output only. The title of the source of the citation.
    """

    uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    Output only. The URI of the source of the citation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
