

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_partial_name_options_name_part_spec_truncation_indicator import (
    SocialGraphApiProtoPartialNameOptionsNamePartSpecTruncationIndicator,
)


class SocialGraphApiProtoPartialNameOptionsNamePartSpec(UniversalBaseModel):
    """
    Specifies how each piece of the name should be handled. Names are structured into given name and family name and this allows an independent specification for each of these pieces. Very limited preprocessing is done for this option (leading whitespace trimming mostly). Composed names are treated as a single unit and are not broken down.
    """

    hide_all: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hideAll"),
        pydantic.Field(alias="hideAll", description="Completely omit that part of the name."),
    ] = None
    """
    Completely omit that part of the name.
    """

    show_all: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="showAll"),
        pydantic.Field(
            alias="showAll",
            description="Show the complete name. Note that this does not express the same semantics as show_first_n_chars=length_of_name, because when regenerating a shortened name the new name could have more characters, thus yielding a different result.",
        ),
    ] = None
    """
    Show the complete name. Note that this does not express the same semantics as show_first_n_chars=length_of_name, because when regenerating a shortened name the new name could have more characters, thus yielding a different result.
    """

    show_first_n_chars: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="showFirstNChars"),
        pydantic.Field(
            alias="showFirstNChars",
            description='Show first `n` characters. Same note about characters referring to "grapheme_clusters" applies.',
        ),
    ] = None
    """
    Show first `n` characters. Same note about characters referring to "grapheme_clusters" applies.
    """

    show_initial: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="showInitial"),
        pydantic.Field(
            alias="showInitial",
            description='Show only the initial, i.e., a single character. Note that "character" refers to "user-perceived" characters, aka a "grapheme cluster". See go/morphology for more details.',
        ),
    ] = None
    """
    Show only the initial, i.e., a single character. Note that "character" refers to "user-perceived" characters, aka a "grapheme cluster". See go/morphology for more details.
    """

    truncation_indicator: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoPartialNameOptionsNamePartSpecTruncationIndicator],
        FieldMetadata(alias="truncationIndicator"),
        pydantic.Field(
            alias="truncationIndicator",
            description="Which truncation indicator to use after the shortened piece of the name. Will be ignored for the `hide_all` or `show_all` options.",
        ),
    ] = None
    """
    Which truncation indicator to use after the shortened piece of the name. Will be ignored for the `hide_all` or `show_all` options.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
