

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .financings_contract_fee_fee_charge import FinancingsContractFeeFeeCharge
from .financings_contract_fee_fee_charge_type import FinancingsContractFeeFeeChargeType


class FinancingsContractFee(UniversalBaseModel):
    """
    Objeto que traz o conjunto de informações necessárias para demonstrar a composição das taxas de juros remuneratórios da Modalidade de crédito
    """

    fee_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="feeName"),
        pydantic.Field(alias="feeName", description="Denominação da Tarifa pactuada"),
    ]
    """
    Denominação da Tarifa pactuada
    """

    fee_code: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="feeCode"),
        pydantic.Field(alias="feeCode", description="Sigla identificadora da tarifa pactuada"),
    ]
    """
    Sigla identificadora da tarifa pactuada
    """

    fee_charge_type: typing_extensions.Annotated[
        FinancingsContractFeeFeeChargeType,
        FieldMetadata(alias="feeChargeType"),
        pydantic.Field(alias="feeChargeType", description="Tipo de cobrança para a tarifa pactuada no contrato."),
    ]
    """
    Tipo de cobrança para a tarifa pactuada no contrato.
    """

    fee_charge: typing_extensions.Annotated[
        FinancingsContractFeeFeeCharge,
        FieldMetadata(alias="feeCharge"),
        pydantic.Field(
            alias="feeCharge",
            description='"Forma de cobrança relativa a tarifa pactuada no contrato. (Vide Enum)\n- Mínimo\n- Máximo\n- Fixo\n- Percentual"',
        ),
    ]
    """
    "Forma de cobrança relativa a tarifa pactuada no contrato. (Vide Enum)
    - Mínimo
    - Máximo
    - Fixo
    - Percentual"
    """

    fee_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="feeAmount"),
        pydantic.Field(
            alias="feeAmount",
            description='"Valor monetário da tarifa pactuada no contrato. Preenchimento obrigatório quando a forma de cobrança for: Mínimo, Máximo ou Fixo"',
        ),
    ] = None
    """
    "Valor monetário da tarifa pactuada no contrato. Preenchimento obrigatório quando a forma de cobrança for: Mínimo, Máximo ou Fixo"
    """

    fee_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="feeRate"),
        pydantic.Field(
            alias="feeRate",
            description="É o valor da tarifa em percentual pactuada no contrato. \n[Restrição] Preenchimento obrigatório quando a forma de cobrança for Percentual. Exemplo: 0.0150 = 1,5%.",
        ),
    ] = None
    """
    É o valor da tarifa em percentual pactuada no contrato. 
    [Restrição] Preenchimento obrigatório quando a forma de cobrança for Percentual. Exemplo: 0.0150 = 1,5%.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
