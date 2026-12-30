

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .email_address import EmailAddress
from .name import Name
from .phone_number import PhoneNumber
from .photo import Photo


class Person(UniversalBaseModel):
    """
    Object to represent a person.
    """

    email_addresses: typing_extensions.Annotated[
        typing.Optional[typing.List[EmailAddress]],
        FieldMetadata(alias="emailAddresses"),
        pydantic.Field(alias="emailAddresses", description="The person's email addresses"),
    ] = None
    """
    The person's email addresses
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The resource name of the person to provide information about. See [`People.get`](https://developers.google.com/people/api/rest/v1/people/get) from the Google People API.
    """

    obfuscated_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="obfuscatedId"),
        pydantic.Field(alias="obfuscatedId", description="Obfuscated ID of a person."),
    ] = None
    """
    Obfuscated ID of a person.
    """

    person_names: typing_extensions.Annotated[
        typing.Optional[typing.List[Name]],
        FieldMetadata(alias="personNames"),
        pydantic.Field(alias="personNames", description="The person's name"),
    ] = None
    """
    The person's name
    """

    phone_numbers: typing_extensions.Annotated[
        typing.Optional[typing.List[PhoneNumber]],
        FieldMetadata(alias="phoneNumbers"),
        pydantic.Field(alias="phoneNumbers", description="The person's phone numbers"),
    ] = None
    """
    The person's phone numbers
    """

    photos: typing.Optional[typing.List[Photo]] = pydantic.Field(default=None)
    """
    A person's read-only photo. A picture shown next to the person's name to help others recognize the person in search results.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
