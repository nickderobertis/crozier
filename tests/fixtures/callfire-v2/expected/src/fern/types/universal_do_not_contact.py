

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UniversalDoNotContact(UniversalBaseModel):
    """
    Represents a Universal (platform-wide) Do-Not-Contact object for a given phone number. Shows whether inbound/outbound actions are allowed for a given number.
    """

    from_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fromNumber"),
        pydantic.Field(
            alias="fromNumber", description="Optional source number in E.164 format (11-digit). Example: 12132000384"
        ),
    ] = None
    """
    Optional source number in E.164 format (11-digit). Example: 12132000384
    """

    inbound_call: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inboundCall"),
        pydantic.Field(
            alias="inboundCall", description="If toNumber can receive calls or If toNumber can call fromNumber."
        ),
    ] = None
    """
    If toNumber can receive calls or If toNumber can call fromNumber.
    """

    inbound_text: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inboundText"),
        pydantic.Field(
            alias="inboundText", description="If toNumber can receive texts or If toNumber can text fromNumber."
        ),
    ] = None
    """
    If toNumber can receive texts or If toNumber can text fromNumber.
    """

    outbound_call: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="outboundCall"),
        pydantic.Field(
            alias="outboundCall", description="If toNumber can send calls or If fromNumber can call toNumber."
        ),
    ] = None
    """
    If toNumber can send calls or If fromNumber can call toNumber.
    """

    outbound_text: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="outboundText"),
        pydantic.Field(
            alias="outboundText", description="If toNumber can send texts or If fromNumber can text toNumber."
        ),
    ] = None
    """
    If toNumber can send texts or If fromNumber can text toNumber.
    """

    to_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="toNumber"),
        pydantic.Field(
            alias="toNumber", description="destination DNC number in E.164 format (11-digit). Example: 12132000384"
        ),
    ] = None
    """
    destination DNC number in E.164 format (11-digit). Example: 12132000384
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
