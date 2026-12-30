

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudDlpInfoTypes(UniversalBaseModel):
    phone_number: typing.Optional[bool] = None
    email_address: typing.Optional[bool] = None
    credit_card_number: typing.Optional[bool] = None
    iban_code: typing.Optional[bool] = None
    ip_address: typing.Optional[bool] = None
    passport: typing.Optional[bool] = None
    vat_number: typing.Optional[bool] = None
    medical_record_number: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
