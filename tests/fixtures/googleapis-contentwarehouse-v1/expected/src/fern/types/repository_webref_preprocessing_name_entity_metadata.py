

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_preprocessing_original_names import RepositoryWebrefPreprocessingOriginalNames


class RepositoryWebrefPreprocessingNameEntityMetadata(UniversalBaseModel):
    """
    Metadata about a name. There are two metadata protos, whose content is meant to be similar but their usage different: NameEntityMetadata for readability and ConceptNameMetadata for size / decoding speed. NameEntityMetadata is propagated to GlobalNameInfo and EntityJoin tables, while ConceptNameMetadata is propagated from EntityJoins to the name matching tables and later to the Webref's/QRef's output. To add a new metadata field in the Names pipeline, and propagate it to EntityJoins and Names matching tables, it is necessary to: (1) Add the field to NameEntityMetadata, and a corresponding data representation in ConceptNameMetadata. (2) Populate the field in NameVariantSignals.name_metadata, from any source. This can be done in a corresponding NameProcessor. (3) Update the library name-metadata.h/cc to make sure that the metadata field is: a) merged correctly when merging two NameSignals; and b) transformed to the corresponding field in ConceptNameMetadata proto. Next available tag: 22.
    """

    is_bypassed_name: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isBypassedName"),
        pydantic.Field(
            alias="isBypassedName",
            description="There is a limit of entities per name for which we can keep name signals and score. This flag is set to true for names that by-passed per-name-scoring, as there were too many entities for the name.",
        ),
    ] = None
    """
    There is a limit of entities per name for which we can keep name signals and score. This flag is set to true for names that by-passed per-name-scoring, as there were too many entities for the name.
    """

    is_compound_name: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isCompoundName"),
        pydantic.Field(
            alias="isCompoundName", description="This name is a generated compound name to pass primary pruning."
        ),
    ] = None
    """
    This name is a generated compound name to pass primary pruning.
    """

    is_compound_retrieval_key: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isCompoundRetrievalKey"),
        pydantic.Field(
            alias="isCompoundRetrievalKey",
            description='Indicates special compound retrieval keys, like "Compound $mid1 $mid2"',
        ),
    ] = None
    """
    Indicates special compound retrieval keys, like "Compound $mid1 $mid2"
    """

    is_dictionary_term: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDictionaryTerm"),
        pydantic.Field(
            alias="isDictionaryTerm", description="This is set to true if the entity corresponds to a dictionary term."
        ),
    ] = None
    """
    This is set to true if the entity corresponds to a dictionary term.
    """

    is_event_retrieval_key: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isEventRetrievalKey"),
        pydantic.Field(alias="isEventRetrievalKey", description="If true, this name is an event retrieval key."),
    ] = None
    """
    If true, this name is an event retrieval key.
    """

    is_generated_name: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isGeneratedName"),
        pydantic.Field(alias="isGeneratedName", description="This name is generated from other names."),
    ] = None
    """
    This name is generated from other names.
    """

    is_generated_streetname: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isGeneratedStreetname"),
        pydantic.Field(alias="isGeneratedStreetname", description="This name is a generated street name."),
    ] = None
    """
    This name is a generated street name.
    """

    is_hierarchy_propagated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isHierarchyPropagated"),
        pydantic.Field(
            alias="isHierarchyPropagated", description="This name is added by name propagation in hierarchy."
        ),
    ] = None
    """
    This name is added by name propagation in hierarchy.
    """

    is_isbn: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isIsbn"),
        pydantic.Field(alias="isIsbn", description="This name is an ISBN."),
    ] = None
    """
    This name is an ISBN.
    """

    is_lyrics_content: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLyricsContent"),
        pydantic.Field(alias="isLyricsContent", description="This name comes from recording lyrics content."),
    ] = None
    """
    This name comes from recording lyrics content.
    """

    is_phone_number: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPhoneNumber"),
        pydantic.Field(alias="isPhoneNumber", description="This name is a phone number."),
    ] = None
    """
    This name is a phone number.
    """

    is_refcon_name: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRefconName"),
        pydantic.Field(alias="isRefconName", description="This name is used for refcon."),
    ] = None
    """
    This name is used for refcon.
    """

    is_reference_name: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isReferenceName"),
        pydantic.Field(
            alias="isReferenceName",
            description="This name is a reference name, only for internal usage, this name should not go into matching table without support of other signals.",
        ),
    ] = None
    """
    This name is a reference name, only for internal usage, this name should not go into matching table without support of other signals.
    """

    is_refpage_url: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRefpageUrl"),
        pydantic.Field(alias="isRefpageUrl", description="This name is the URL of a reference page."),
    ] = None
    """
    This name is the URL of a reference page.
    """

    is_reverse_unique_property_name: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isReverseUniquePropertyName"),
        pydantic.Field(
            alias="isReverseUniquePropertyName",
            description="This name is generated from a reverse unique property of the entity.",
        ),
    ] = None
    """
    This name is generated from a reverse unique property of the entity.
    """

    is_strong_identifier: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isStrongIdentifier"),
        pydantic.Field(alias="isStrongIdentifier", description="This name is a strong identifier for this entity."),
    ] = None
    """
    This name is a strong identifier for this entity.
    """

    is_synonym_or_fuzzy_match: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSynonymOrFuzzyMatch"),
        pydantic.Field(alias="isSynonymOrFuzzyMatch", description="Set if the name is coming from synonyms."),
    ] = None
    """
    Set if the name is coming from synonyms.
    """

    is_trusted_allcaps_name: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isTrustedAllcapsName"),
        pydantic.Field(
            alias="isTrustedAllcapsName", description="If true, this name is a trusted name if it is in ALLCAPS."
        ),
    ] = None
    """
    If true, this name is a trusted name if it is in ALLCAPS.
    """

    is_unnormalized_name: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isUnnormalizedName"),
        pydantic.Field(
            alias="isUnnormalizedName",
            description="If true, do not do tokenization when compute fprint hash for this name.",
        ),
    ] = None
    """
    If true, do not do tokenization when compute fprint hash for this name.
    """

    not_generated_name: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="notGeneratedName"),
        pydantic.Field(
            alias="notGeneratedName",
            description="This name is clearly not generated(aka. at least one source of this name is not generated). This field is added for simplifying generated name tag while merging. Do not use this metadata directly.",
        ),
    ] = None
    """
    This name is clearly not generated(aka. at least one source of this name is not generated). This field is added for simplifying generated name tag while merging. Do not use this metadata directly.
    """

    original_names: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefPreprocessingOriginalNames],
        FieldMetadata(alias="originalNames"),
        pydantic.Field(
            alias="originalNames",
            description="Original versions of the name (before normalization). Used as query for the entity by Explicit Entity Search.",
        ),
    ] = None
    """
    Original versions of the name (before normalization). Used as query for the entity by Explicit Entity Search.
    """

    suppress_tokenization: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="suppressTokenization"),
        pydantic.Field(
            alias="suppressTokenization", description="Whether or not to suppress tokenization on this name."
        ),
    ] = None
    """
    Whether or not to suppress tokenization on this name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
