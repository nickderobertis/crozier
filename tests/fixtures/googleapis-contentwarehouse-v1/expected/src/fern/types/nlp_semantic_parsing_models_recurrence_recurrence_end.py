

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_date_time_annotation import NlpSemanticParsingDateTimeAnnotation


class NlpSemanticParsingModelsRecurrenceRecurrenceEnd(UniversalBaseModel):
    """
    The end of the recurrence can be represented in one of three ways. 1. An abstract DateTime. (inclusive) 2. An absolute timestamp, in milliseconds from UTC epoch. 3. A number of occurrences. Exactly one of the fields [end_date_time, end_millis, num_occurrences] in this message must be set. Repeating tasks for which the user did not specify an end date are automatically given a reasonable end conditions by the system and auto_renew will be set to true. Similarly, if the user- provided end date is too far in the future to reasonably create all instances, the server will set an auto_renew_until end condition.
    """

    auto_renew: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="autoRenew"),
        pydantic.Field(
            alias="autoRenew",
            description="Should be used in cases where the size of the recurrence is infinite (no end date specified), in which case we rely on an offline process to extend. Set by server only, setting it on a new recurrence will throw an exception.",
        ),
    ] = None
    """
    Should be used in cases where the size of the recurrence is infinite (no end date specified), in which case we rely on an offline process to extend. Set by server only, setting it on a new recurrence will throw an exception.
    """

    auto_renew_until: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDateTimeAnnotation],
        FieldMetadata(alias="autoRenewUntil"),
        pydantic.Field(
            alias="autoRenewUntil",
            description="Used in cases where the recurrence is too large to create in a single transaction. In this case we create a manageable number of instances initially and rely on an offline process to continually extend the recurrence until this date. Set by server only, setting it on a new recurrence will throw an exception.",
        ),
    ] = None
    """
    Used in cases where the recurrence is too large to create in a single transaction. In this case we create a manageable number of instances initially and rely on an offline process to continually extend the recurrence until this date. Set by server only, setting it on a new recurrence will throw an exception.
    """

    end_date_time: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDateTimeAnnotation],
        FieldMetadata(alias="endDateTime"),
        pydantic.Field(alias="endDateTime"),
    ] = None
    end_millis: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endMillis"),
        pydantic.Field(alias="endMillis", description="Deprecated - prefer end_date_time.absolute_time_ms."),
    ] = None
    """
    Deprecated - prefer end_date_time.absolute_time_ms.
    """

    num_occurrences: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numOccurrences"),
        pydantic.Field(
            alias="numOccurrences",
            description="Note that auto-renewing is not supported in conjunction with num_occurrences. Therefore we impose a hard limit of 1000 when using this field.",
        ),
    ] = None
    """
    Note that auto-renewing is not supported in conjunction with num_occurrences. Therefore we impose a hard limit of 1000 when using this field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
