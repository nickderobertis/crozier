

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .knowledge_verticals_weather_proto_user_specified_location import (
    KnowledgeVerticalsWeatherProtoUserSpecifiedLocation,
)
from .nlp_semantic_parsing_local_basic_location import NlpSemanticParsingLocalBasicLocation
from .nlp_semantic_parsing_local_contact_location import NlpSemanticParsingLocalContactLocation
from .nlp_semantic_parsing_local_location_constraint import NlpSemanticParsingLocalLocationConstraint
from .quality_dialog_manager_local_result import QualityDialogManagerLocalResult


class NlpSemanticParsingLocalLocation(UniversalBaseModel):
    """
    There are a few types of locations: - Basic locations are sequences of location elements which can be either actual locations or modifiers. E.g., "Mountain View CA 94040" may be the sequence "Mountain View" (an actual location), "CA" (an actual location, and "94040" (a numeric modifier). - Compound locations: these are two locations combined by a joiner. E.g., "Target in Mountain View CA 94040" has the joiner "in" and two basic locations ("Target", and "Mountain View CA 94040"). Note that the definition is recursive, e.g., "Parking garage near Target in Mountain View". - Vicinity location: indicates an area around a certain location. The area can be defined by time or space. E.g., "within 1 hour of Palo Alto", "10 blocks from Union Square", "a few miles from here". Next ID: 14 LINT.IfChange()
    """

    basic_location: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalBasicLocation],
        FieldMetadata(alias="basicLocation"),
        pydantic.Field(alias="basicLocation", description="Exactly one of the location types should be populated."),
    ] = None
    """
    Exactly one of the location types should be populated.
    """

    compound_location: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingLocalCompoundLocation"],
        FieldMetadata(alias="compoundLocation"),
        pydantic.Field(alias="compoundLocation"),
    ] = None
    contact_location: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalContactLocation],
        FieldMetadata(alias="contactLocation"),
        pydantic.Field(
            alias="contactLocation", description="DEPRECATED. Instead, use LocationElement.contact_location."
        ),
    ] = None
    """
    DEPRECATED. Instead, use LocationElement.contact_location.
    """

    is_merged: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isMerged"),
        pydantic.Field(
            alias="isMerged", description="True if the location is merged, for example by CombineLocationsFn."
        ),
    ] = None
    """
    True if the location is merged, for example by CombineLocationsFn.
    """

    location_constraint: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingLocalLocationConstraint]],
        FieldMetadata(alias="locationConstraint"),
        pydantic.Field(
            alias="locationConstraint",
            description='The constraint includes various constraints on the location such as amenities, price range, ratings, or attributes such as new, cheap, etc. These constraints are a part of the location but are not modeled as location elements and are not included in the location text. The (debatable) motivation is that they do not stand on their own and are not an intrinsic part of the location. Note on texts and spans. For a location such as "kid friendly hotels with an indoor pool" we expect to get a basic location with a single location element and two constraints: - For the location element: - Both text and span match "hotels" - For the first constraint: - Both text and span match "kid friendly" - For the second constraint: - Both text and span match "indoor pool" - For the full location: - text: "hotels" - span covers "kid friendly hotels with an indoor pool"',
        ),
    ] = None
    """
    The constraint includes various constraints on the location such as amenities, price range, ratings, or attributes such as new, cheap, etc. These constraints are a part of the location but are not modeled as location elements and are not included in the location text. The (debatable) motivation is that they do not stand on their own and are not an intrinsic part of the location. Note on texts and spans. For a location such as "kid friendly hotels with an indoor pool" we expect to get a basic location with a single location element and two constraints: - For the location element: - Both text and span match "hotels" - For the first constraint: - Both text and span match "kid friendly" - For the second constraint: - Both text and span match "indoor pool" - For the full location: - text: "hotels" - span covers "kid friendly hotels with an indoor pool"
    """

    num_bytes: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numBytes"), pydantic.Field(alias="numBytes")
    ] = None
    resolved_local_result: typing_extensions.Annotated[
        typing.Optional[QualityDialogManagerLocalResult],
        FieldMetadata(alias="resolvedLocalResult"),
        pydantic.Field(
            alias="resolvedLocalResult",
            description="A LocalResult corresponding to the location the user specified, populated by local dialog (generally following a search). This field will only be set if the location is unambiguous, possibly following a series of disambiguation turns of dialog.",
        ),
    ] = None
    """
    A LocalResult corresponding to the location the user specified, populated by local dialog (generally following a search). This field will only be set if the location is unambiguous, possibly following a series of disambiguation turns of dialog.
    """

    start_byte: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startByte"),
        pydantic.Field(
            alias="startByte",
            description="The span, in the raw input, which corresponds to this location, expressed as a byte offset and byte size. This allows the extraction of the location string as it appears in the raw text.",
        ),
    ] = None
    """
    The span, in the raw input, which corresponds to this location, expressed as a byte offset and byte size. This allows the extraction of the location string as it appears in the raw text.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string representation of the location. Depending on the annotators and the location itself the string may represent the raw query, the pre-processed query, or something else. As a non-trivial example, for [target address mountain view] we will generate the text "target mountain view" without "address". We make a best-effort to come up with a good string, but make no formal guarantees. You should never present this text directly to outside users.
    """

    user_specified_location: typing_extensions.Annotated[
        typing.Optional[KnowledgeVerticalsWeatherProtoUserSpecifiedLocation],
        FieldMetadata(alias="userSpecifiedLocation"),
        pydantic.Field(
            alias="userSpecifiedLocation",
            description="A location info including featureId and lat/lng that uniquely identifies the location the user specified.",
        ),
    ] = None
    """
    A location info including featureId and lat/lng that uniquely identifies the location the user specified.
    """

    vicinity_location: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingLocalVicinityLocation"],
        FieldMetadata(alias="vicinityLocation"),
        pydantic.Field(alias="vicinityLocation"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_local_compound_location import NlpSemanticParsingLocalCompoundLocation
from .nlp_semantic_parsing_local_vicinity_location import NlpSemanticParsingLocalVicinityLocation

update_forward_refs(
    NlpSemanticParsingLocalLocation,
    NlpSemanticParsingLocalCompoundLocation=NlpSemanticParsingLocalCompoundLocation,
    NlpSemanticParsingLocalVicinityLocation=NlpSemanticParsingLocalVicinityLocation,
)
