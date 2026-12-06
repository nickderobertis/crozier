

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .financings_balloon_payment import FinancingsBalloonPayment
from .financings_instalments_type_contract_remaining import FinancingsInstalmentsTypeContractRemaining
from .financings_instalments_type_number_of_instalments import FinancingsInstalmentsTypeNumberOfInstalments


class FinancingsInstalments(UniversalBaseModel):
    """
    Conjunto de informações referentes às parcelas / prestações da operação de crédito de financiamentos contratada
    """

    type_number_of_instalments: typing_extensions.Annotated[
        FinancingsInstalmentsTypeNumberOfInstalments,
        FieldMetadata(alias="typeNumberOfInstalments"),
        pydantic.Field(
            alias="typeNumberOfInstalments",
            description="Tipo de prazo total do contrato referente à modalidade de crédito informada.",
        ),
    ]
    """
    Tipo de prazo total do contrato referente à modalidade de crédito informada.
    """

    total_number_of_instalments: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalNumberOfInstalments"),
        pydantic.Field(
            alias="totalNumberOfInstalments",
            description="Prazo Total segundo o tipo (dia, semana, mês, ano) referente à Modalidade de Crédito informada.",
        ),
    ] = None
    """
    Prazo Total segundo o tipo (dia, semana, mês, ano) referente à Modalidade de Crédito informada.
    """

    type_contract_remaining: typing_extensions.Annotated[
        FinancingsInstalmentsTypeContractRemaining,
        FieldMetadata(alias="typeContractRemaining"),
        pydantic.Field(
            alias="typeContractRemaining",
            description="Tipo de prazo remanescente do contrato referente à modalidade de crédito informada.   ",
        ),
    ]
    """
    Tipo de prazo remanescente do contrato referente à modalidade de crédito informada.   
    """

    contract_remaining_number: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="contractRemainingNumber"),
        pydantic.Field(
            alias="contractRemainingNumber",
            description="Prazo Remanescente segundo o tipo (dia, semana, mês, ano) referente à Modalidade de Crédito informada.",
        ),
    ] = None
    """
    Prazo Remanescente segundo o tipo (dia, semana, mês, ano) referente à Modalidade de Crédito informada.
    """

    paid_instalments: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="paidInstalments"),
        pydantic.Field(
            alias="paidInstalments",
            description="Quantidade de prestações pagas. (No caso de modalidades que não possuam parcelas, o número de prestações é igual a zero)",
        ),
    ] = None
    """
    Quantidade de prestações pagas. (No caso de modalidades que não possuam parcelas, o número de prestações é igual a zero)
    """

    due_instalments: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="dueInstalments"),
        pydantic.Field(
            alias="dueInstalments",
            description="Quantidade de prestações a vencer.(No caso de modalidades que não possuam parcelas, o número de prestações é igual a zero)",
        ),
    ] = None
    """
    Quantidade de prestações a vencer.(No caso de modalidades que não possuam parcelas, o número de prestações é igual a zero)
    """

    past_due_instalments: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pastDueInstalments"),
        pydantic.Field(
            alias="pastDueInstalments",
            description="Quantidade de prestações vencidas. (No caso de modalidades que não possuam parcelas, o número de prestações é igual a zero)",
        ),
    ] = None
    """
    Quantidade de prestações vencidas. (No caso de modalidades que não possuam parcelas, o número de prestações é igual a zero)
    """

    balloon_payments: typing_extensions.Annotated[
        typing.Optional[typing.List[FinancingsBalloonPayment]],
        FieldMetadata(alias="balloonPayments"),
        pydantic.Field(
            alias="balloonPayments",
            description="Lista que traz as datas de vencimento e valor das parcelas não regulares do contrato da modalidade de crédito consultada",
        ),
    ] = None
    """
    Lista que traz as datas de vencimento e valor das parcelas não regulares do contrato da modalidade de crédito consultada
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
