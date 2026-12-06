

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .financings_charge_over_parcel_charge_type import FinancingsChargeOverParcelChargeType


class FinancingsChargeOverParcel(UniversalBaseModel):
    charge_type: typing_extensions.Annotated[
        FinancingsChargeOverParcelChargeType,
        FieldMetadata(alias="chargeType"),
        pydantic.Field(alias="chargeType", description="Tipo de encargo pactuado no contrato."),
    ]
    """
    Tipo de encargo pactuado no contrato.
    """

    charge_additional_info: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="chargeAdditionalInfo"),
        pydantic.Field(
            alias="chargeAdditionalInfo",
            description="Campo livre para preenchimento das informações adicionais referente ao encargo.\n[Restrição] Obrigatório quando chargeType for igual 'OUTROS'.",
        ),
    ]
    """
    Campo livre para preenchimento das informações adicionais referente ao encargo.
    [Restrição] Obrigatório quando chargeType for igual 'OUTROS'.
    """

    charge_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="chargeAmount"),
        pydantic.Field(
            alias="chargeAmount",
            description="Valor do pagamento do encargo pago fora da parcela. Expresso em valor monetário com até 4 casas decimais.",
        ),
    ] = None
    """
    Valor do pagamento do encargo pago fora da parcela. Expresso em valor monetário com até 4 casas decimais.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
