

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_external_account_identification_code1 import AeExternalAccountIdentificationCode1
from .identification0 import Identification0


class AeCashAccount50(UniversalBaseModel):
    """
    Provides the details to identify the beneficiary account.
    """

    scheme_name: typing_extensions.Annotated[
        AeExternalAccountIdentificationCode1, FieldMetadata(alias="schemeName"), pydantic.Field(alias="schemeName")
    ]
    identification: Identification0

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
