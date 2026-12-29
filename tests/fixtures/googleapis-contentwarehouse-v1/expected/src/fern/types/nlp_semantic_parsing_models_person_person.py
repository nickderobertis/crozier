

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_person_person_annotation_source_item import (
    NlpSemanticParsingModelsPersonPersonAnnotationSourceItem,
)
from .quality_qrewrite_alternative_name_info import QualityQrewriteAlternativeNameInfo
from .quality_qrewrite_personal_contact_data import QualityQrewritePersonalContactData


class NlpSemanticParsingModelsPersonPerson(UniversalBaseModel):
    alternative_name_info: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityQrewriteAlternativeNameInfo]],
        FieldMetadata(alias="alternativeNameInfo"),
        pydantic.Field(
            alias="alternativeNameInfo",
            description='Alternative names like "John" for "Joan", with info such as RecognitionAlternateSource indicating where is it from.',
        ),
    ] = None
    """
    Alternative names like "John" for "Joan", with info such as RecognitionAlternateSource indicating where is it from.
    """

    alternative_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="alternativeNames"),
        pydantic.Field(
            alias="alternativeNames",
            description="Alternative names, e.g., names with similar pronunciation, Kathy and Cathy.",
        ),
    ] = None
    """
    Alternative names, e.g., names with similar pronunciation, Kathy and Cathy.
    """

    annotation_source: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingModelsPersonPersonAnnotationSourceItem]],
        FieldMetadata(alias="annotationSource"),
        pydantic.Field(alias="annotationSource"),
    ] = None
    contact_data: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityQrewritePersonalContactData]],
        FieldMetadata(alias="contactData"),
        pydantic.Field(alias="contactData", description="Contact metadata. Only available for personal contact."),
    ] = None
    """
    Contact metadata. Only available for personal contact.
    """

    eval_data: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingAnnotationEvalData"],
        FieldMetadata(alias="evalData"),
        pydantic.Field(
            alias="evalData",
            description="Required, but should only be used inside Aqua. Must not be used by outside clients!!",
        ),
    ] = None
    """
    Required, but should only be used inside Aqua. Must not be used by outside clients!!
    """

    is_person_group_reference: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPersonGroupReference"),
        pydantic.Field(
            alias="isPersonGroupReference",
            description="Indicates whether $Person is used for person-group reference. If true, then the PersonalContactData in repeated contact_data field probably correspond to a group of different persons, where $Person is used to represent family, kids, parents, etc.",
        ),
    ] = None
    """
    Indicates whether $Person is used for person-group reference. If true, then the PersonalContactData in repeated contact_data field probably correspond to a group of different persons, where $Person is used to represent family, kids, parents, etc.
    """

    is_personal_contact: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPersonalContact"),
        pydantic.Field(
            alias="isPersonalContact",
            description="Whether the person is from personal contacts (e.g. Focus contacts or device contacts) or the person is constructed from a Gaia profile visible to the user (e.g. via Family Service).",
        ),
    ] = None
    """
    Whether the person is from personal contacts (e.g. Focus contacts or device contacts) or the person is constructed from a Gaia profile visible to the user (e.g. via Family Service).
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the person without normalizations, preserves casing of the raw text, but removes possible prefix/suffix. For example: raw_text: "Mr. John" normalized_text: "john" name: "John" raw_text: "Tüll" normalized_text: "tuell" name: "Tüll"
    """

    normalized_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="normalizedText"),
        pydantic.Field(
            alias="normalizedText",
            description="Normalized text produced by annotator. Some annotators generate a normalized version to help better match with contact list.",
        ),
    ] = None
    """
    Normalized text produced by annotator. Some annotators generate a normalized version to help better match with contact list.
    """

    pkg_semantics: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingQRefAnnotation"],
        FieldMetadata(alias="pkgSemantics"),
        pydantic.Field(
            alias="pkgSemantics",
            description="Contains information about a Copley Person reference (go/copley-people). Note that this contains no information about the resolved people (e.g. names, phone numbers) but only about the user's reference. Resolution metadata is stored in contact_data.pkg_person.",
        ),
    ] = None
    """
    Contains information about a Copley Person reference (go/copley-people). Note that this contains no information about the resolved people (e.g. names, phone numbers) but only about the user's reference. Resolution metadata is stored in contact_data.pkg_person.
    """

    raw_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="rawText"), pydantic.Field(alias="rawText")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_q_ref_annotation import NlpSemanticParsingQRefAnnotation
from .nlp_semantic_parsing_annotation_eval_data import NlpSemanticParsingAnnotationEvalData

update_forward_refs(
    NlpSemanticParsingModelsPersonPerson,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
    NlpSemanticParsingQRefAnnotation=NlpSemanticParsingQRefAnnotation,
)
