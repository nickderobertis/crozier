

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .composite_doc_partial_update_info_last_full_indexing_info import CompositeDocPartialUpdateInfoLastFullIndexingInfo


class CompositeDocPartialUpdateInfo(UniversalBaseModel):
    """
    Contains information about the partial updates present in a partial CompositeDoc.
    """

    goldmine_annotator_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="goldmineAnnotatorNames"),
        pydantic.Field(
            alias="goldmineAnnotatorNames",
            description="List of goldmine annotator updates present in the enclosing partial cdoc.",
        ),
    ] = None
    """
    List of goldmine annotator updates present in the enclosing partial cdoc.
    """

    images_signal_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="imagesSignalNames"),
        pydantic.Field(
            alias="imagesSignalNames",
            description="List of images signal updates present in the enclosing partial cdoc. Images signal name for a images signal is the unique name for the signal according to SignalSpec.",
        ),
    ] = None
    """
    List of images signal updates present in the enclosing partial cdoc. Images signal name for a images signal is the unique name for the signal according to SignalSpec.
    """

    last_full_indexing_info: typing_extensions.Annotated[
        typing.Optional[typing.List[CompositeDocPartialUpdateInfoLastFullIndexingInfo]],
        FieldMetadata(alias="lastFullIndexingInfo"),
        pydantic.Field(
            alias="lastFullIndexingInfo", description="Contains last full indexing information for partial updates."
        ),
    ] = None
    """
    Contains last full indexing information for partial updates.
    """

    should_lookup_docjoins_tier: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="shouldLookupDocjoinsTier"),
        pydantic.Field(
            alias="shouldLookupDocjoinsTier",
            description="Which tier we should do cdoc lookup to merge partial cdocs. This uses the integer value of indexing.selection.CorpusId. NOT intended for other usage.",
        ),
    ] = None
    """
    Which tier we should do cdoc lookup to merge partial cdocs. This uses the integer value of indexing.selection.CorpusId. NOT intended for other usage.
    """

    signal_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="signalNames"),
        pydantic.Field(
            alias="signalNames",
            description="List of signal updates present in the enclosing partial cdoc. Signal name for a signal is unique name for the signal according to SignalSpec.",
        ),
    ] = None
    """
    List of signal updates present in the enclosing partial cdoc. Signal name for a signal is unique name for the signal according to SignalSpec.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
