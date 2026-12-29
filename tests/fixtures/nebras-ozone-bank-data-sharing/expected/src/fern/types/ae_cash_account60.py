

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_external_account_identification_code import AeExternalAccountIdentificationCode
from .identification0 import Identification0
from .name0 import Name0


class AeCashAccount60(UniversalBaseModel):
    """
    Creditor account details available in case the transaction is a Debit transaction.
    """

    scheme_name: typing_extensions.Annotated[
        typing.Optional[AeExternalAccountIdentificationCode],
        FieldMetadata(alias="schemeName"),
        pydantic.Field(alias="schemeName"),
    ] = None
    identification: typing.Optional[Identification0] = None
    name: typing.Optional[Name0] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
