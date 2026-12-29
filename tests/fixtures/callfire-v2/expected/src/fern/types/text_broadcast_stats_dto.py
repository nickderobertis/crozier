

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TextBroadcastStatsDto(UniversalBaseModel):
    """
    ~
    """

    billed_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="billedAmount"),
        pydantic.Field(alias="billedAmount", description="~"),
    ] = None
    """
    ~
    """

    do_not_text_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="doNotTextCount"),
        pydantic.Field(alias="doNotTextCount", description="~"),
    ] = None
    """
    ~
    """

    error_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="errorCount"), pydantic.Field(alias="errorCount", description="~")
    ] = None
    """
    ~
    """

    recieved_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="recievedCount"),
        pydantic.Field(alias="recievedCount", description="~"),
    ] = None
    """
    ~
    """

    remaining_outbound_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="remainingOutboundCount"),
        pydantic.Field(alias="remainingOutboundCount", description="~"),
    ] = None
    """
    ~
    """

    sent_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="sentCount"), pydantic.Field(alias="sentCount", description="~")
    ] = None
    """
    ~
    """

    too_big_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="tooBigCount"), pydantic.Field(alias="tooBigCount", description="~")
    ] = None
    """
    ~
    """

    total_outbound_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalOutboundCount"),
        pydantic.Field(alias="totalOutboundCount", description="~"),
    ] = None
    """
    ~
    """

    unsent_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="unsentCount"), pydantic.Field(alias="unsentCount", description="~")
    ] = None
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
