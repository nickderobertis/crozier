

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DoNotContact(UniversalBaseModel):
    """
    Represents an opted out contact
    """

    call: typing.Optional[bool] = pydantic.Field(default=None)
    """
    A number on Do-Not-Call list
    """

    campaign_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="campaignId"),
        pydantic.Field(
            alias="campaignId", description="An Id of a campaign which was used to send a message to DNC number"
        ),
    ] = None
    """
    An Id of a campaign which was used to send a message to DNC number
    """

    created: typing.Optional[int] = pydantic.Field(default=None)
    """
    A time when a given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT
    """

    inbound_call: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="inboundCall"), pydantic.Field(alias="inboundCall", description="~")
    ] = None
    """
    ~
    """

    inbound_text: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="inboundText"), pydantic.Field(alias="inboundText", description="~")
    ] = None
    """
    ~
    """

    number: typing.Optional[str] = pydantic.Field(default=None)
    """
    A single DNC number in E.164 format (11-digit). Example: 12132000384
    """

    source: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of DNC source (can be the name of DNC list that user uploads to CallFire)
    """

    text: typing.Optional[bool] = pydantic.Field(default=None)
    """
    A number on Do-Not-Text list
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
