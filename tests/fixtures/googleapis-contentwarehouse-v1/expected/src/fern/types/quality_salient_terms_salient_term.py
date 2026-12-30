

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class QualitySalientTermsSalientTerm(UniversalBaseModel):
    """
    SalientTerm can be two things depending on where this message is. When right under a SalientTermSet, it is a normalized term and weight pair, along with other term-level data. When under another SalientTerm message, it is a non-normalized original term (see original_term field).
    """

    idf: typing.Optional[float] = pydantic.Field(default=None)
    """
    idf of the original_term. Used by Accumulator2. This field is only available in debug mode.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    label can be two things depending on where this message is. When right under a SalientTermSet, it is the normalized term returned by quality_salient_terms::utils::NormalizeTerm() from salient_terms_utils.h. When under another SalientTerm message, it is the original term as found in a signal (see original_term field).
    """

    original_term: typing_extensions.Annotated[
        typing.Optional[typing.List["QualitySalientTermsSalientTerm"]],
        FieldMetadata(alias="originalTerm"),
        pydantic.Field(
            alias="originalTerm",
            description="original_term are the different ways we found this normalized term in the signals. They are in increasing idf order (the most common version first). An empty string means that this original term is the same as the label field in the parent SalientTerm message. NOTE: Please do not access this field directly. Use quality_salient_terms::utils::OriginalTermsIterator from salient_terms_utils.h instead.",
        ),
    ] = None
    """
    original_term are the different ways we found this normalized term in the signals. They are in increasing idf order (the most common version first). An empty string means that this original term is the same as the label field in the parent SalientTerm message. NOTE: Please do not access this field directly. Use quality_salient_terms::utils::OriginalTermsIterator from salient_terms_utils.h instead.
    """

    salience: typing.Optional[float] = pydantic.Field(default=None)
    """
    salience is the importance of the term as a descriptor in [0, 1] (the higher the more important). This field takes precedence over weight field below. NOTE: Please do not access this field directly. Use quality_salient_terms::utils::GetSalience() from salient_terms_utils.h instead.
    """

    signal_term: typing_extensions.Annotated[
        typing.Optional[typing.List["QualitySalientTermsSignalTermData"]],
        FieldMetadata(alias="signalTerm"),
        pydantic.Field(
            alias="signalTerm",
            description="signal_term contains extra signal-specific (e.g., body, anchors, clicks) data for this term.",
        ),
    ] = None
    """
    signal_term contains extra signal-specific (e.g., body, anchors, clicks) data for this term.
    """

    virtual_tf: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="virtualTf"),
        pydantic.Field(
            alias="virtualTf",
            description="virtual_tf is the accumulated corrected term frequency from all the signals. This field is only available in debug mode.",
        ),
    ] = None
    """
    virtual_tf is the accumulated corrected term frequency from all the signals. This field is only available in debug mode.
    """

    weight: typing.Optional[int] = pydantic.Field(default=None)
    """
    weight is the importance of the term as a descriptor in [0, 100] (the higher the more important). NOTE: Please do not access this field directly. Use quality_salient_terms::utils::GetSalience() from salient_terms_utils.h instead. DEPRECATED: prefer salience field above.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .quality_salient_terms_signal_term_data import QualitySalientTermsSignalTermData

update_forward_refs(QualitySalientTermsSalientTerm, QualitySalientTermsSignalTermData=QualitySalientTermsSignalTermData)
