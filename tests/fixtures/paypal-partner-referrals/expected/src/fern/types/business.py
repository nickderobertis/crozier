

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .business_address_detail_list import BusinessAddressDetailList
from .business_business_incorporation import BusinessBusinessIncorporation
from .business_document_list import BusinessDocumentList
from .business_industry import BusinessIndustry
from .business_name_detail_list import BusinessNameDetailList
from .business_phone_detail_list import BusinessPhoneDetailList
from .business_type_info import BusinessTypeInfo
from .email_list import EmailList


class Business(UniversalBaseModel):
    business_type: typing.Optional[BusinessTypeInfo] = pydantic.Field(default=None)
    """
    Information related to the business like the nature of business, started date etc.
    """

    business_industry: typing.Optional[BusinessIndustry] = pydantic.Field(default=None)
    """
    Information related to the business like the nature of business, started date etc.
    """

    business_incorporation: typing.Optional[BusinessBusinessIncorporation] = pydantic.Field(default=None)
    """
    Business incorporation information.
    """

    names: typing.Optional[BusinessNameDetailList] = None
    emails: typing.Optional[EmailList] = None
    website: typing.Optional[str] = pydantic.Field(default=None)
    """
    Website of the business.
    """

    addresses: typing.Optional[BusinessAddressDetailList] = None
    phones: typing.Optional[BusinessPhoneDetailList] = None
    documents: typing.Optional[BusinessDocumentList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
