

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_identification import AeIdentification
from .ae_name import AeName
from .ae_risk_external_account_identification_code import AeRiskExternalAccountIdentificationCode


class AeAdditionalAccountHolderIdentifiersItem(UniversalBaseModel):
    """
    Provides the details to identify an account.
    """

    scheme_name: typing_extensions.Annotated[
        AeRiskExternalAccountIdentificationCode, FieldMetadata(alias="SchemeName"), pydantic.Field(alias="SchemeName")
    ]
    identification: typing_extensions.Annotated[
        AeIdentification, FieldMetadata(alias="Identification"), pydantic.Field(alias="Identification")
    ]
    name: typing_extensions.Annotated[
        typing.Optional[AeName], FieldMetadata(alias="Name"), pydantic.Field(alias="Name")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
