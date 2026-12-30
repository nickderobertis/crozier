

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LegalCitationLawLevel(UniversalBaseModel):
    """
    Law have tree-like sturcture (title, section, etc), but the levels and their names are not fixed. e.g., we could have: US Constitution -> Article 3 -> Section 4, OR, US Code -> Title 12 -> Chapter 6 -> Sub-chapter I -> Section 602, OR, US Code -> Title 10 -> Sub-title A -> Part 2 -> Chapter 32 -> Section 523. We use a repeated group to represent this structure. NOTE: Always insert higher levels before lower levels,
    """

    depth: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Depth"),
        pydantic.Field(alias="Depth", description="A counter that specifies the depth of the level in the parse"),
    ] = None
    """
    A counter that specifies the depth of the level in the parse
    """

    level_type_normalized: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="LevelTypeNormalized"),
        pydantic.Field(alias="LevelTypeNormalized", description='"SECTION, TITLE, PART, etc."'),
    ] = None
    """
    "SECTION, TITLE, PART, etc."
    """

    level_type_source_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="LevelTypeSourceText"),
        pydantic.Field(alias="LevelTypeSourceText", description='"Section, Sect., §, etc"'),
    ] = None
    """
    "Section, Sect., §, etc"
    """

    level_type_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="LevelTypeString"),
        pydantic.Field(alias="LevelTypeString", description="deprecated"),
    ] = None
    """
    deprecated
    """

    name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Name"),
        pydantic.Field(alias="Name", description="The name of the chapter/section/etc."),
    ] = None
    """
    The name of the chapter/section/etc.
    """

    type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Type"), pydantic.Field(alias="Type", description="deprecated")
    ] = None
    """
    deprecated
    """

    value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Value"),
        pydantic.Field(alias="Value", description='"3", "42(a)", etc'),
    ] = None
    """
    "3", "42(a)", etc
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
