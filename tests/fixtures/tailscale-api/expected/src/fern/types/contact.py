

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Contact(UniversalBaseModel):
    """
    A tailnet contact.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The contact's email address.
    """

    fallback_email: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fallbackEmail"),
        pydantic.Field(
            alias="fallbackEmail",
            description="The email address used when contact's email address has not been verified.",
        ),
    ] = None
    """
    The email address used when contact's email address has not been verified.
    """

    needs_verification: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="needsVerification"),
        pydantic.Field(
            alias="needsVerification",
            description="Indicates whether the contact's email address still needs to be verified.",
        ),
    ] = None
    """
    Indicates whether the contact's email address still needs to be verified.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
