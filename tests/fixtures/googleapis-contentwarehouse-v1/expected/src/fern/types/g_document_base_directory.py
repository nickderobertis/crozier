

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GDocumentBaseDirectory(UniversalBaseModel):
    """
    The Directory proto group holds snippet and title metadata which is made available to the snippet code. The proto group was originally created for metadata coming from the Google Web Directory (gwd) project. It has since come to be used to hold metadata from gwd and other sources.
    """

    category: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Category"),
        pydantic.Field(alias="Category", description="encoded in UTF8"),
    ] = None
    """
    encoded in UTF8
    """

    description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Description"),
        pydantic.Field(alias="Description", description="encoded in UTF8"),
    ] = None
    """
    encoded in UTF8
    """

    description_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="DescriptionScore"), pydantic.Field(alias="DescriptionScore")
    ] = None
    identifier: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Identifier"),
        pydantic.Field(alias="Identifier", description='"gwd", etc.'),
    ] = None
    """
    "gwd", etc.
    """

    language: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Language"),
        pydantic.Field(alias="Language", description="go/language-enum"),
    ] = None
    """
    go/language-enum
    """

    title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Title"), pydantic.Field(alias="Title", description="encoded in UTF8")
    ] = None
    """
    encoded in UTF8
    """

    title_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="TitleScore"),
        pydantic.Field(
            alias="TitleScore",
            description="Deprecated; do not use. There is no code populating these fields as of Oct 2017.",
        ),
    ] = None
    """
    Deprecated; do not use. There is no code populating these fields as of Oct 2017.
    """

    url: typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias="URL"), pydantic.Field(alias="URL")] = (
        None
    )

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
