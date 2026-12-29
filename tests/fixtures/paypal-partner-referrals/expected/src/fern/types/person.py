

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .birth_details import BirthDetails
from .country_code import CountryCode
from .person_address_detail_list import PersonAddressDetailList
from .person_document_list import PersonDocumentList
from .person_name_list import PersonNameList
from .person_phone_detail_list import PersonPhoneDetailList


class Person(UniversalBaseModel):
    """
    Details of the person or party.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The encrypted party ID.
    """

    names: typing.Optional[PersonNameList] = None
    citizenship: typing.Optional[CountryCode] = pydantic.Field(default=None)
    """
    The citizenship country code of the person.
    """

    addresses: typing.Optional[PersonAddressDetailList] = None
    phones: typing.Optional[PersonPhoneDetailList] = None
    birth_details: typing.Optional[BirthDetails] = pydantic.Field(default=None)
    """
    The person's birth details.
    """

    documents: typing.Optional[PersonDocumentList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
