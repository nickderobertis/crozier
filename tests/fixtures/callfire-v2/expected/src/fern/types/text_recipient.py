

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media import Media


class TextRecipient(UniversalBaseModel):
    """
    A recipient of a text message. You should provide either phone number or contact id of existing contact
    """

    attributes: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    A map of string attributes associated with a recipient
    """

    contact_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contactId"),
        pydantic.Field(alias="contactId", description="An id of existing contact in account"),
    ] = None
    """
    An id of existing contact in account
    """

    from_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fromNumber"), pydantic.Field(alias="fromNumber", description="~")
    ] = None
    """
    ~
    """

    media: typing.Optional[typing.List[Media]] = pydantic.Field(default=None)
    """
    A list of media objects' ids associated with a text message
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    A text message
    """

    phone_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="phoneNumber"),
        pydantic.Field(
            alias="phoneNumber",
            description="Phone number in E.164 format (11-digit) or short code. Example: 12132000384, 67076",
        ),
    ] = None
    """
    Phone number in E.164 format (11-digit) or short code. Example: 12132000384, 67076
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
