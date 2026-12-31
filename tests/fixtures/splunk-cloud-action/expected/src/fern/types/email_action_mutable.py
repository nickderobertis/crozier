

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EmailActionMutable(UniversalBaseModel):
    addresses: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    An array of email addresses to include as recipients. Requires a special permission set for use. Please DO NOT include actual bouncing emails in automated testing.
    """

    body: typing.Optional[str] = pydantic.Field(default=None)
    """
    HTML content to send as the body of the email. You can use a template in this field.
    """

    body_plain_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bodyPlainText"),
        pydantic.Field(
            alias="bodyPlainText",
            description="Optional text to send as the text/plain part of the email. If this field is not set for an email action, the Action service converts the value from the body field to text and sends that as the text/plain part when invoking the action. You can use a template in this field.",
        ),
    ] = None
    """
    Optional text to send as the text/plain part of the email. If this field is not set for an email action, the Action service converts the value from the body field to text and sends that as the text/plain part when invoking the action. You can use a template in this field.
    """

    from_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fromName"),
        pydantic.Field(
            alias="fromName",
            description="Optional text providing a human-friendly name for the sender. Must be less than or equal to 81 characters. You can use a template in this field.",
        ),
    ] = None
    """
    Optional text providing a human-friendly name for the sender. Must be less than or equal to 81 characters. You can use a template in this field.
    """

    members: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    An array of tenant member names, whose profile email addresses will be included as recipients.
    """

    subject: typing.Optional[str] = pydantic.Field(default=None)
    """
    The subject of the email. You can use a template in this field.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human-readable title for the action. Must be less than or equal to 128 characters.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
