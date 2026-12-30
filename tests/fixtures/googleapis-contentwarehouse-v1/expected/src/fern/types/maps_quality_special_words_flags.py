

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MapsQualitySpecialWordsFlags(UniversalBaseModel):
    """
    Flags that describe the information about a special word. If you add another flag please add it to the special words implemenation in google3/maps/quality/internal/special_words.cc. -- Next available id: 22 --
    """

    is_alley_affix: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isAlleyAffix"),
        pydantic.Field(
            alias="isAlleyAffix",
            description='An affix that indicates an alley. Alleys are unnamed, numbered routes that are always linked to a "parent street". As these parent streets can be named e.g. "7th street" and alleys might be referred to as "7th alley", we need to be able to distinguish those affixes. For more details about alleys see go/vn-alley-geocoding.',
        ),
    ] = None
    """
    An affix that indicates an alley. Alleys are unnamed, numbered routes that are always linked to a "parent street". As these parent streets can be named e.g. "7th street" and alleys might be referred to as "7th alley", we need to be able to distinguish those affixes. For more details about alleys see go/vn-alley-geocoding.
    """

    is_common_word: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isCommonWord"),
        pydantic.Field(alias="isCommonWord", description="Common words E.g.: center, park, etc."),
    ] = None
    """
    Common words E.g.: center, park, etc.
    """

    is_deconstructible: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDeconstructible"),
        pydantic.Field(
            alias="isDeconstructible",
            description='Whether this special word is part of a name without a separator (like e.g. suffix "strasse" in Freigutstrasse).',
        ),
    ] = None
    """
    Whether this special word is part of a name without a separator (like e.g. suffix "strasse" in Freigutstrasse).
    """

    is_directional_modifier: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDirectionalModifier"),
        pydantic.Field(alias="isDirectionalModifier", description="Directional modifier. E.g.: north, south, etc."),
    ] = None
    """
    Directional modifier. E.g.: north, south, etc.
    """

    is_distance_marker: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDistanceMarker"),
        pydantic.Field(
            alias="isDistanceMarker", description="An affix that indicates distance marker on a route, e.g., 'km'."
        ),
    ] = None
    """
    An affix that indicates distance marker on a route, e.g., 'km'.
    """

    is_forbidden_word: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isForbiddenWord"),
        pydantic.Field(alias="isForbiddenWord", description="Whether geo paths are forbidden to contain this word."),
    ] = None
    """
    Whether geo paths are forbidden to contain this word.
    """

    is_house_id_identifier: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isHouseIdIdentifier"),
        pydantic.Field(alias="isHouseIdIdentifier", description="A keyword for a house id."),
    ] = None
    """
    A keyword for a house id.
    """

    is_intersection_connector: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isIntersectionConnector"),
        pydantic.Field(alias="isIntersectionConnector", description="Intersection. E.g.: and, at, corner."),
    ] = None
    """
    Intersection. E.g.: and, at, corner.
    """

    is_landmark_identifier: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLandmarkIdentifier"),
        pydantic.Field(
            alias="isLandmarkIdentifier", description='An affix that indicates a landmark, e.g. "opposite", "near" etc.'
        ),
    ] = None
    """
    An affix that indicates a landmark, e.g. "opposite", "near" etc.
    """

    is_language_indicator: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLanguageIndicator"),
        pydantic.Field(
            alias="isLanguageIndicator", description="Language indicator. E.g.: platz in German, straat in Dutch."
        ),
    ] = None
    """
    Language indicator. E.g.: platz in German, straat in Dutch.
    """

    is_name_synonym: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isNameSynonym"),
        pydantic.Field(
            alias="isNameSynonym",
            description="Whether this is a name synonym and should be allowed to be matched on when searching (that is, added to the retrieval query with the name/ prefix).",
        ),
    ] = None
    """
    Whether this is a name synonym and should be allowed to be matched on when searching (that is, added to the retrieval query with the name/ prefix).
    """

    is_not_for_legacy_street_number_detection: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isNotForLegacyStreetNumberDetection"),
        pydantic.Field(
            alias="isNotForLegacyStreetNumberDetection",
            description="Terms which are not allowed to be used by the legacy street number detection.",
        ),
    ] = None
    """
    Terms which are not allowed to be used by the legacy street number detection.
    """

    is_not_optionalizable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isNotOptionalizable"),
        pydantic.Field(
            alias="isNotOptionalizable", description="Terms which are not allowed to be treated as optional."
        ),
    ] = None
    """
    Terms which are not allowed to be treated as optional.
    """

    is_number: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isNumber"),
        pydantic.Field(alias="isNumber", description="Numbers. E.g.: 1, one, 2, two."),
    ] = None
    """
    Numbers. E.g.: 1, one, 2, two.
    """

    is_number_suffix: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isNumberSuffix"),
        pydantic.Field(alias="isNumberSuffix", description="E.g. suffixes in French: bis, ter."),
    ] = None
    """
    E.g. suffixes in French: bis, ter.
    """

    is_optional: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isOptional"),
        pydantic.Field(alias="isOptional", description="Is this special word optional?"),
    ] = None
    """
    Is this special word optional?
    """

    is_ordinal_number: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isOrdinalNumber"),
        pydantic.Field(alias="isOrdinalNumber", description="E.g.: 1st, first."),
    ] = None
    """
    E.g.: 1st, first.
    """

    is_penalized_if_missing: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPenalizedIfMissing"),
        pydantic.Field(
            alias="isPenalizedIfMissing", description="Optional terms that should not geocode by themselves."
        ),
    ] = None
    """
    Optional terms that should not geocode by themselves.
    """

    is_personal_title: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPersonalTitle"),
        pydantic.Field(alias="isPersonalTitle", description="Personal titles (e.g. doctor, professor, general, etc.)"),
    ] = None
    """
    Personal titles (e.g. doctor, professor, general, etc.)
    """

    is_stop_word: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isStopWord"),
        pydantic.Field(alias="isStopWord", description="E.g.: the, in, near, where."),
    ] = None
    """
    E.g.: the, in, near, where.
    """

    is_street_number_identifier: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isStreetNumberIdentifier"),
        pydantic.Field(
            alias="isStreetNumberIdentifier",
            description='A keyword that denotes a street number, e.g. "number", "unit" etc.',
        ),
    ] = None
    """
    A keyword that denotes a street number, e.g. "number", "unit" etc.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
