

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .composite_doc_partial_update_info_last_full_indexing_info_corpus import (
    CompositeDocPartialUpdateInfoLastFullIndexingInfoCorpus,
)


class CompositeDocPartialUpdateInfoLastFullIndexingInfo(UniversalBaseModel):
    """
    Last full indexing information for the partial CDoc.
    """

    corpus: typing.Optional[CompositeDocPartialUpdateInfoLastFullIndexingInfoCorpus] = pydantic.Field(default=None)
    """
    The corpus of last full updates.
    """

    last_full_indexing_ts_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastFullIndexingTsMicros"),
        pydantic.Field(
            alias="lastFullIndexingTsMicros", description="Last full update indexing timestamp in microseconds."
        ),
    ] = None
    """
    Last full update indexing timestamp in microseconds.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
