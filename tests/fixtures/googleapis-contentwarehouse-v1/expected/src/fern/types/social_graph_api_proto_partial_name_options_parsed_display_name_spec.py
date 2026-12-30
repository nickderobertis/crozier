

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_partial_name_options_parsed_display_name_spec_truncation_indicator import (
    SocialGraphApiProtoPartialNameOptionsParsedDisplayNameSpecTruncationIndicator,
)


class SocialGraphApiProtoPartialNameOptionsParsedDisplayNameSpec(UniversalBaseModel):
    """
    These options use more sophisticated logic from a location-aware name detector to parse the full name of a user into structured parts and operate on those parts. For more information on how names are parsed, see the NameOccurrence proto definition: http://google3/quality/peoplesearch/namedetector/detector/proto/name_occurrence.proto?l=50&rcl=334484707 In general, when parsing display names the following rules will apply to *all* specs: - Hyphenated names are broken down: "Angelina Jollie-Pit" is pre-processed as "Angelina Jollie Pitt"; - Prefixes are ignored: "Prof. Albus Dumbledore" is pre-processed as "Albus Dumbledore"; - Auxiliaries are ignored: "Luís de Camões" is pre-processed as "Luís Camões". Next ID: 8
    """

    all_initials_from_parsed_name: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allInitialsFromParsedName"),
        pydantic.Field(
            alias="allInitialsFromParsedName",
            description='Extract an initial from each parsed name. For example, "Niels Henrik David Bohr" yields "N. H. D. B.". Other special cases are treated as follows:',
        ),
    ] = None
    """
    Extract an initial from each parsed name. For example, "Niels Henrik David Bohr" yields "N. H. D. B.". Other special cases are treated as follows:
    """

    first_initial_and_first_last_name: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="firstInitialAndFirstLastName"),
        pydantic.Field(
            alias="firstInitialAndFirstLastName",
            description='Show the initial of the very first name and the first last name, e.g. "Hugo Daniel Hernandez Garcia" yields "H. Hernandez".',
        ),
    ] = None
    """
    Show the initial of the very first name and the first last name, e.g. "Hugo Daniel Hernandez Garcia" yields "H. Hernandez".
    """

    first_initial_and_very_last_name: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="firstInitialAndVeryLastName"),
        pydantic.Field(
            alias="firstInitialAndVeryLastName",
            description='Show the initial of the very first name and the very last name, e.g. "Ana Maria Silva" yields "A. Silva".',
        ),
    ] = None
    """
    Show the initial of the very first name and the very last name, e.g. "Ana Maria Silva" yields "A. Silva".
    """

    knowledge_graph_name_shortening: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="knowledgeGraphNameShortening"),
        pydantic.Field(
            alias="knowledgeGraphNameShortening",
            description="Shorten the display name using the Knowledge Graph name shortener (go/short-names).",
        ),
    ] = None
    """
    Shorten the display name using the Knowledge Graph name shortener (go/short-names).
    """

    truncation_indicator: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoPartialNameOptionsParsedDisplayNameSpecTruncationIndicator],
        FieldMetadata(alias="truncationIndicator"),
        pydantic.Field(
            alias="truncationIndicator",
            description="Which truncation indicator to use after each shortened part of the name. Will be ignored for the `knowledge_graph_name_shortening` option.",
        ),
    ] = None
    """
    Which truncation indicator to use after each shortened part of the name. Will be ignored for the `knowledge_graph_name_shortening` option.
    """

    very_first_name_and_all_initials: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="veryFirstNameAndAllInitials"),
        pydantic.Field(
            alias="veryFirstNameAndAllInitials",
            description='Show the full very first name and all the other initials, e.g. "Ana Maria Silva" yields "Ana M. S.".',
        ),
    ] = None
    """
    Show the full very first name and all the other initials, e.g. "Ana Maria Silva" yields "Ana M. S.".
    """

    very_first_name_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="veryFirstNameOnly"),
        pydantic.Field(
            alias="veryFirstNameOnly", description='Show the very first name only, e.g. "Ana Maria Silva" yields "Ana".'
        ),
    ] = None
    """
    Show the very first name only, e.g. "Ana Maria Silva" yields "Ana".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
