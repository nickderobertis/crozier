

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EmailAddress(UniversalBaseModel):
    """
    A person's email address.
    """

    custom_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="customType"),
        pydantic.Field(
            alias="customType",
            description="If the value of type is custom, this property contains the custom type string.",
        ),
    ] = None
    """
    If the value of type is custom, this property contains the custom type string.
    """

    email_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="emailAddress"),
        pydantic.Field(alias="emailAddress", description="The email address."),
    ] = None
    """
    The email address.
    """

    email_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="emailUrl"),
        pydantic.Field(alias="emailUrl", description="The URL to send email."),
    ] = None
    """
    The URL to send email.
    """

    primary: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates if this is the user's primary email. Only one entry can be marked as primary.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of the email account. Acceptable values are: "custom", "home", "other", "work".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
