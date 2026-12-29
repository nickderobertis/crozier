

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ScienceCitationAuthor(UniversalBaseModel):
    """
    author names should be in the order specified in the paper
    """

    comment: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Comment"), pydantic.Field(alias="Comment")
    ] = None
    department: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Department"),
        pydantic.Field(alias="Department", description="not in bibtex - from paper"),
    ] = None
    """
    not in bibtex - from paper
    """

    email: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Email"), pydantic.Field(alias="Email")
    ] = None
    guess_order_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="GuessOrderType"),
        pydantic.Field(
            alias="GuessOrderType",
            description="Tracks the GuessNameOrder case used to parse this author name, defaults to 0 simply means that GuessNameOrder wasn't used.",
        ),
    ] = None
    """
    Tracks the GuessNameOrder case used to parse this author name, defaults to 0 simply means that GuessNameOrder wasn't used.
    """

    id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="ID"),
        pydantic.Field(alias="ID", description="Author ID. Formatted as idtype:id"),
    ] = None
    """
    Author ID. Formatted as idtype:id
    """

    institution: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Institution"),
        pydantic.Field(alias="Institution", description="not in bibtex - from paper"),
    ] = None
    """
    not in bibtex - from paper
    """

    is_cjk_foreign_name: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="IsCJKForeignName"), pydantic.Field(alias="IsCJKForeignName")
    ] = None
    is_corresponding_author: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsCorrespondingAuthor"),
        pydantic.Field(alias="IsCorrespondingAuthor"),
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
        typing.Optional[int],
        FieldMetadata(alias="Type"),
        pydantic.Field(alias="Type", description="Type is one of the contributors types. Writers are the default."),
    ] = None
    """
    Type is one of the contributors types. Writers are the default.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
