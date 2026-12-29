

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .corpus_selection_info_corpus import CorpusSelectionInfoCorpus


class CorpusSelectionInfo(UniversalBaseModel):
    corpus: typing.Optional[CorpusSelectionInfoCorpus] = None
    corpus_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="corpusScore"),
        pydantic.Field(alias="corpusScore", description="Corpus specific score for an image"),
    ] = None
    """
    Corpus specific score for an image
    """

    is_selected_for_indexing: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSelectedForIndexing"),
        pydantic.Field(alias="isSelectedForIndexing", description="Whether an image was selected for indexing."),
    ] = None
    """
    Whether an image was selected for indexing.
    """

    referrer_docid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="referrerDocid"),
        pydantic.Field(alias="referrerDocid", description="Set of referrers indexed with the image."),
    ] = None
    """
    Set of referrers indexed with the image.
    """

    referrer_urls: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="referrerUrls"),
        pydantic.Field(alias="referrerUrls", description="Set of referrer urls indexed with the image."),
    ] = None
    """
    Set of referrer urls indexed with the image.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
