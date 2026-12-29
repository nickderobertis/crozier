

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Recipient(UniversalBaseModel):
    """
    A recipient of a campaign action. It can be a phone number, contact, or contact list with attributes added to an action, one of these values should be set
    """

    attributes: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Map of user-defined string attributes associated with recipient
    """

    contact_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contactId"),
        pydantic.Field(alias="contactId", description="An id of existing contact used as recipient"),
    ] = None
    """
    An id of existing contact used as recipient
    """

    from_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fromNumber"), pydantic.Field(alias="fromNumber", description="~")
    ] = None
    """
    ~
    """

    phone_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="phoneNumber"),
        pydantic.Field(
            alias="phoneNumber",
            description="A recipient's phone number in E.164 format (11-digit) or short code. Example: 12132000384, 67076",
        ),
    ] = None
    """
    A recipient's phone number in E.164 format (11-digit) or short code. Example: 12132000384, 67076
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
