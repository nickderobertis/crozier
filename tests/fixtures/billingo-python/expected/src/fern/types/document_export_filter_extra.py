

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ledger_number_information import LedgerNumberInformation


class DocumentExportFilterExtra(UniversalBaseModel):
    tensoft_vkod: typing.Optional[str] = None
    ledger_number: typing.Optional[LedgerNumberInformation] = None
    forintsoft_konyvelesi_naplo_szam: typing.Optional[str] = None
    positive_ledger_number: typing.Optional[str] = None
    negative_ledger_number: typing.Optional[str] = None
    rlb_kata: typing.Optional[bool] = None
    rlb_note: typing.Optional[str] = None
    novitax_naplokod: typing.Optional[str] = None
    use_gross_values: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
