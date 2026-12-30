

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .quality_salient_terms_doc_data import QualitySalientTermsDocData
from .quality_salient_terms_salient_term_set_version import QualitySalientTermsSalientTermSetVersion


class QualitySalientTermsSalientTermSet(UniversalBaseModel):
    """
    SalientTermSet is a collection of terms (unigrams and bigrams) with associated weights that can describe something. The "salient terms".
    """

    doc_data: typing_extensions.Annotated[
        typing.Optional[QualitySalientTermsDocData],
        FieldMetadata(alias="docData"),
        pydantic.Field(alias="docData", description="doc_data contain additional salient-term-set-level data."),
    ] = None
    """
    doc_data contain additional salient-term-set-level data.
    """

    salient_term: typing_extensions.Annotated[
        typing.Optional[typing.List["QualitySalientTermsSalientTerm"]],
        FieldMetadata(alias="salientTerm"),
        pydantic.Field(
            alias="salientTerm",
            description="salient_term is the list of terms that are good descriptors, sorted in decreasing order of weight.",
        ),
    ] = None
    """
    salient_term is the list of terms that are good descriptors, sorted in decreasing order of weight.
    """

    version: typing.Optional[QualitySalientTermsSalientTermSetVersion] = pydantic.Field(default=None)
    """
    version is the Salient Terms version used to create the SalientTermSet. This is specific to web documents salient terms.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .quality_salient_terms_salient_term import QualitySalientTermsSalientTerm

update_forward_refs(QualitySalientTermsSalientTermSet, QualitySalientTermsSalientTerm=QualitySalientTermsSalientTerm)
