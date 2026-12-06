

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .financings_finance_charge_charge_type import FinancingsFinanceChargeChargeType


class FinancingsFinanceCharge(UniversalBaseModel):
    """
    Conjunto de informações referentes à identificação da operação de crédito
    """

    charge_type: typing_extensions.Annotated[
        FinancingsFinanceChargeChargeType,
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
            description="Campo de preenchimento obrigatório se selecionada a opção 'OUTROS' em Tipo de encargo pactuado no contrato.\n[Restrição] Obrigatório se selecionada a opção 'OUTROS' em Tipo de encargo pactuado no contrato.",
        ),
    ]
    """
    Campo de preenchimento obrigatório se selecionada a opção 'OUTROS' em Tipo de encargo pactuado no contrato.
    [Restrição] Obrigatório se selecionada a opção 'OUTROS' em Tipo de encargo pactuado no contrato.
    """

    charge_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="chargeRate"),
        pydantic.Field(
            alias="chargeRate",
            description="Representa o valor do encargo em percentual pactuado no contrato. Exemplo: 0.0210 (=2.1%).",
        ),
    ] = None
    """
    Representa o valor do encargo em percentual pactuado no contrato. Exemplo: 0.0210 (=2.1%).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
