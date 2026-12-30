

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .copley_lexical_metadata import CopleyLexicalMetadata
from .copley_subreference_reference_personal_reference_types_item import (
    CopleySubreferenceReferencePersonalReferenceTypesItem,
)


class CopleySubreferenceReference(UniversalBaseModel):
    """
    Represents a reference that may be part of a larger compound reference. For example, "my brother's birthday" will have a subreference that may have references for "my brother".
    """

    personal_reference_types: typing_extensions.Annotated[
        typing.Optional[typing.List[CopleySubreferenceReferencePersonalReferenceTypesItem]],
        FieldMetadata(alias="personalReferenceTypes"),
        pydantic.Field(
            alias="personalReferenceTypes",
            description="Type of reference. There may be multiple for a single reference (e.g. relationship and contact).",
        ),
    ] = None
    """
    Type of reference. There may be multiple for a single reference (e.g. relationship and contact).
    """

    reference_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="referenceScore"),
        pydantic.Field(
            alias="referenceScore", description="Highest reference score for any references merged in this span."
        ),
    ] = None
    """
    Highest reference score for any references merged in this span.
    """

    relationship_lexical_info: typing_extensions.Annotated[
        typing.Optional[CopleyLexicalMetadata],
        FieldMetadata(alias="relationshipLexicalInfo"),
        pydantic.Field(
            alias="relationshipLexicalInfo",
            description='Only set for unresolved relationship references and can be used to get the canonical word for the relationship (e.g. "mother") in TTS.',
        ),
    ] = None
    """
    Only set for unresolved relationship references and can be used to get the canonical word for the relationship (e.g. "mother") in TTS.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
