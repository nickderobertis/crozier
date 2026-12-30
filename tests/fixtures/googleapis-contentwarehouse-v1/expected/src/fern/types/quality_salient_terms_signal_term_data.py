

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .quality_salient_terms_signal_term_data_source import QualitySalientTermsSignalTermDataSource


class QualitySalientTermsSignalTermData(UniversalBaseModel):
    """
    SignalTermData is signal-specific term-level information. Stores mostly internal data as it is one of the primary data structures used in the populators.
    """

    bigram_discount_tf: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="bigramDiscountTf"),
        pydantic.Field(
            alias="bigramDiscountTf",
            description="The deduction of bigram counts from its unigram children. This field is only available in debug mode.",
        ),
    ] = None
    """
    The deduction of bigram counts from its unigram children. This field is only available in debug mode.
    """

    bigramness: typing.Optional[float] = pydantic.Field(default=None)
    """
    How much we trust this bigram. For bigrams only. Range: [0.0, 1.0] This field is only available in debug mode.
    """

    centrality: typing.Optional[float] = pydantic.Field(default=None)
    """
    Measures how topical this term is to a particular signal. A term like "lincoln" in the Abraham Lincoln's Wikipedia page should have a centrality close to 1.0 while non-central terms like "florida" should have a centrality close to 0.0. Range: [0.0, 1.0] This field is only available in debug mode.
    """

    corrected_tf: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="correctedTf"),
        pydantic.Field(
            alias="correctedTf",
            description="The final term frequency for a particular term. This field is only available in debug mode.",
        ),
    ] = None
    """
    The final term frequency for a particular term. This field is only available in debug mode.
    """

    expected_tf: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="expectedTf"),
        pydantic.Field(
            alias="expectedTf",
            description="The term frequency we were expecting for a term given its IDF. Range: [0, observed_volume] This field is only available in debug mode.",
        ),
    ] = None
    """
    The term frequency we were expecting for a term given its IDF. Range: [0, observed_volume] This field is only available in debug mode.
    """

    global_npmi: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="globalNpmi"),
        pydantic.Field(
            alias="globalNpmi",
            description="Global NPMI. For bigrams only. This is a measure of the quality of bigrams calculated using IDF. Range: [-1.0, 1.0] This field is only available in debug mode.",
        ),
    ] = None
    """
    Global NPMI. For bigrams only. This is a measure of the quality of bigrams calculated using IDF. Range: [-1.0, 1.0] This field is only available in debug mode.
    """

    idf: typing.Optional[float] = pydantic.Field(default=None)
    """
    The IDF of the label of a particular term. For a canonical term, this is the mean IDF of its originals, weighted by their observed TF. This field is only available in debug mode.
    """

    is_bigram: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isBigram"),
        pydantic.Field(
            alias="isBigram",
            description="Whether or not this term is a bigram. This field is only available in debug mode.",
        ),
    ] = None
    """
    Whether or not this term is a bigram. This field is only available in debug mode.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    Raw string that identifies a particular term. This field is only available in debug mode.
    """

    local_npmi: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="localNpmi"),
        pydantic.Field(
            alias="localNpmi",
            description="Local NPMI (normalized pointwise mutual information). For bigrams only. This is a measure of the quality of bigrams calculated using observed TF. Range: [-1.0, 1.0] This field is only available in debug mode.",
        ),
    ] = None
    """
    Local NPMI (normalized pointwise mutual information). For bigrams only. This is a measure of the quality of bigrams calculated using observed TF. Range: [-1.0, 1.0] This field is only available in debug mode.
    """

    observed_tf: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="observedTf"),
        pydantic.Field(
            alias="observedTf",
            description="The observed term frequency in a particular signal. This field is only available in debug mode.",
        ),
    ] = None
    """
    The observed term frequency in a particular signal. This field is only available in debug mode.
    """

    original_term: typing_extensions.Annotated[
        typing.Optional[typing.List["QualitySalientTermsSignalTermData"]],
        FieldMetadata(alias="originalTerm"),
        pydantic.Field(
            alias="originalTerm",
            description="The list of the original terms for a canonical. This is used in the pipeline and it is not present in the final output. This field is only available in debug mode.",
        ),
    ] = None
    """
    The list of the original terms for a canonical. This is used in the pipeline and it is not present in the final output. This field is only available in debug mode.
    """

    raw_tf: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="rawTf"),
        pydantic.Field(
            alias="rawTf",
            description="The raw term frequency in a particular signal. This field is only available in debug mode.",
        ),
    ] = None
    """
    The raw term frequency in a particular signal. This field is only available in debug mode.
    """

    salience: typing.Optional[float] = pydantic.Field(default=None)
    """
    The measure of how important this term is in this signal. Range: [0.0, 1.0] This field is only available in debug mode.
    """

    source: typing.Optional[QualitySalientTermsSignalTermDataSource] = pydantic.Field(default=None)
    """
    source is the type of the signal of this SignalTermData.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(QualitySalientTermsSignalTermData)
