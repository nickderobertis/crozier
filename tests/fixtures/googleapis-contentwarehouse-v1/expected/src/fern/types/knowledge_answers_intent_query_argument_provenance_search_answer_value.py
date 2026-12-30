

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_id_message import EventIdMessage


class KnowledgeAnswersIntentQueryArgumentProvenanceSearchAnswerValue(UniversalBaseModel):
    """
    The value was carried over from a SearchAnswerValue triggered by a previous query (go/search-answer-values). For example: U: Movies with Tom Cruise. [Movies(actor=/m/tom_cruise)] G: Tom Cruise's movies include Top Gun, The Mummy, and 52 others. U: Reviews for the second one. [Reviews(movie=/m/the_mummy)] The "movie" argument in the last query would have a provenance of SEARCH_ANSWER_VALUE.
    """

    event_id: typing_extensions.Annotated[
        typing.Optional[EventIdMessage],
        FieldMetadata(alias="eventId"),
        pydantic.Field(
            alias="eventId", description="This identifies the SearchAnswerValues where this value was pulled from."
        ),
    ] = None
    """
    This identifies the SearchAnswerValues where this value was pulled from.
    """

    metadata_value_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="metadataValueIndex"),
        pydantic.Field(
            alias="metadataValueIndex",
            description="Each SearchAnswerValue can have a primary value and a list of metadata values. If this index is set, this value was pulled from the metadata value at this index, otherwise it was pulled from the primary value.",
        ),
    ] = None
    """
    Each SearchAnswerValue can have a primary value and a list of metadata values. If this index is set, this value was pulled from the metadata value at this index, otherwise it was pulled from the primary value.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The display text of this answer value. It's taken from the search answer value display text if present, or the canonical name if it's an entity.
    """

    value_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="valueIndex"),
        pydantic.Field(
            alias="valueIndex", description="The index of the SearchAnswerValue where this value was pulled from."
        ),
    ] = None
    """
    The index of the SearchAnswerValue where this value was pulled from.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
