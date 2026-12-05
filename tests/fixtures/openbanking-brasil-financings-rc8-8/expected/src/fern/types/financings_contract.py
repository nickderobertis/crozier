

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .enum_product_sub_type import EnumProductSubType
from .enum_product_type import EnumProductType
from .financings_contract_amortization_scheduled import FinancingsContractAmortizationScheduled
from .financings_contract_fee import FinancingsContractFee
from .financings_contract_instalment_periodicity import FinancingsContractInstalmentPeriodicity
from .financings_contract_interest_rate import FinancingsContractInterestRate
from .financings_finance_charge import FinancingsFinanceCharge


class FinancingsContract(UniversalBaseModel):
    """
    Conjunto de informações referentes à identificação da operação de crédito de financiamentos
    """

    contract_number: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="contractNumber"),
        pydantic.Field(alias="contractNumber", description="Número do contrato dado pela instituição contratante."),
    ]
    """
    Número do contrato dado pela instituição contratante.
    """

    ipoc_code: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="ipocCode"),
        pydantic.Field(
            alias="ipocCode",
            description='"Número padronizado do contrato - IPOC (Identificação Padronizada da Operação de Crédito). Segundo DOC 3040, composta por:\n- **CNPJ da instituição:** 8 (oito) posições iniciais;\n- **Modalidade da operação:** 4 (quatro) posições;\n- **Tipo do cliente:** 1 (uma) posição( 1 = pessoa natural - CPF, 2= pessoa jurídica – CNPJ, 3 = pessoa física no exterior, 4 = pessoa jurídica no exterior, 5 = pessoa natural sem CPF e 6 = pessoa jurídica sem CNPJ);\n- **Código do cliente:** O número de posições varia conforme o tipo do cliente:\n  1. Para clientes pessoa física com CPF (tipo de cliente = 1), informar as 11 (onze) posições do CPF;\n  2. Para clientes pessoa jurídica com CNPJ (tipo de cliente = 2), informar as 8 (oito) posições iniciais do CNPJ;\n  3. Para os demais clientes (tipos de cliente 3, 4, 5 e 6), informar 14 (catorze) posições com complemento de zeros à esquerda se a identificação tiver tamanho inferior;\n- **Código do contrato:** 1 (uma) até 40 (quarenta) posições, sem complemento de caracteres."',
        ),
    ]
    """
    "Número padronizado do contrato - IPOC (Identificação Padronizada da Operação de Crédito). Segundo DOC 3040, composta por:
    - **CNPJ da instituição:** 8 (oito) posições iniciais;
    - **Modalidade da operação:** 4 (quatro) posições;
    - **Tipo do cliente:** 1 (uma) posição( 1 = pessoa natural - CPF, 2= pessoa jurídica – CNPJ, 3 = pessoa física no exterior, 4 = pessoa jurídica no exterior, 5 = pessoa natural sem CPF e 6 = pessoa jurídica sem CNPJ);
    - **Código do cliente:** O número de posições varia conforme o tipo do cliente:
      1. Para clientes pessoa física com CPF (tipo de cliente = 1), informar as 11 (onze) posições do CPF;
      2. Para clientes pessoa jurídica com CNPJ (tipo de cliente = 2), informar as 8 (oito) posições iniciais do CNPJ;
      3. Para os demais clientes (tipos de cliente 3, 4, 5 e 6), informar 14 (catorze) posições com complemento de zeros à esquerda se a identificação tiver tamanho inferior;
    - **Código do contrato:** 1 (uma) até 40 (quarenta) posições, sem complemento de caracteres."
    """

    product_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="productName"),
        pydantic.Field(
            alias="productName",
            description="Denominação/Identificação do nome da Modalidade da Operação de Crédito divulgado ao cliente",
        ),
    ]
    """
    Denominação/Identificação do nome da Modalidade da Operação de Crédito divulgado ao cliente
    """

    product_type: typing_extensions.Annotated[
        EnumProductType, FieldMetadata(alias="productType"), pydantic.Field(alias="productType")
    ]
    product_sub_type: typing_extensions.Annotated[
        EnumProductSubType, FieldMetadata(alias="productSubType"), pydantic.Field(alias="productSubType")
    ]
    contract_date: typing_extensions.Annotated[
        dt.date,
        FieldMetadata(alias="contractDate"),
        pydantic.Field(
            alias="contractDate", description="Data de contratação da operação de crédito. Especificação RFC-3339"
        ),
    ]
    """
    Data de contratação da operação de crédito. Especificação RFC-3339
    """

    disbursement_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="disbursementDate"),
        pydantic.Field(
            alias="disbursementDate", description="Data do Desembolso do valor contratado. Especificação RFC-3339"
        ),
    ] = None
    """
    Data do Desembolso do valor contratado. Especificação RFC-3339
    """

    settlement_date: typing_extensions.Annotated[
        dt.date,
        FieldMetadata(alias="settlementDate"),
        pydantic.Field(
            alias="settlementDate",
            description="Data de liquidação da operação.\n[Restrição] Deve aceitar NA caso não seja retornado pela instituição.",
        ),
    ]
    """
    Data de liquidação da operação.
    [Restrição] Deve aceitar NA caso não seja retornado pela instituição.
    """

    contract_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="contractAmount"),
        pydantic.Field(
            alias="contractAmount",
            description="Valor contratado da operação. Expresso em valor monetário com até 4 casas decimais",
        ),
    ] = None
    """
    Valor contratado da operação. Expresso em valor monetário com até 4 casas decimais
    """

    currency: str = pydantic.Field()
    """
    Moeda referente ao valor da garantia, segundo modelo ISO-4217. p.ex. 'BRL'
    Todos os valores monetários informados estão representados com a moeda vigente do Brasil
    """

    due_date: typing_extensions.Annotated[
        dt.date,
        FieldMetadata(alias="dueDate"),
        pydantic.Field(alias="dueDate", description="Data de vencimento Final da operação. Especificação RFC-3339"),
    ]
    """
    Data de vencimento Final da operação. Especificação RFC-3339
    """

    instalment_periodicity: typing_extensions.Annotated[
        FinancingsContractInstalmentPeriodicity,
        FieldMetadata(alias="instalmentPeriodicity"),
        pydantic.Field(
            alias="instalmentPeriodicity",
            description='"Informação relativa à periodicidade regular das parcelas. (Vide Enum)\nsem periodicidade regular, semanal, quinzenal, mensal, bimestral, trimestral, semestral, anual"',
        ),
    ]
    """
    "Informação relativa à periodicidade regular das parcelas. (Vide Enum)
    sem periodicidade regular, semanal, quinzenal, mensal, bimestral, trimestral, semestral, anual"
    """

    instalment_periodicity_additional_info: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="instalmentPeriodicityAdditionalInfo"),
        pydantic.Field(
            alias="instalmentPeriodicityAdditionalInfo",
            description="Campo obrigatório para complementar a informação relativa à periodicidade de pagamento regular quando tiver a opção OUTROS.\n[Restrição] Obrigatório para complementar a informação relativa da periodicidade de pagamento regular, quando selecionada o tipo ou subtipo OUTRO.       ",
        ),
    ]
    """
    Campo obrigatório para complementar a informação relativa à periodicidade de pagamento regular quando tiver a opção OUTROS.
    [Restrição] Obrigatório para complementar a informação relativa da periodicidade de pagamento regular, quando selecionada o tipo ou subtipo OUTRO.       
    """

    first_instalment_due_date: typing_extensions.Annotated[
        dt.date,
        FieldMetadata(alias="firstInstalmentDueDate"),
        pydantic.Field(alias="firstInstalmentDueDate", description="Data de vencimento primeira parcela do principal"),
    ]
    """
    Data de vencimento primeira parcela do principal
    """

    cet: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="CET"),
        pydantic.Field(
            alias="CET",
            description="CET – Custo Efetivo Total deve ser expresso na forma de taxa percentual anual e   incorpora todos os encargos e despesas incidentes nas operações de crédito (taxa de juro, mas também tarifas, tributos, seguros e outras despesas cobradas).\nO preenchimento deve respeitar as 4 casas decimais, mesmo que venham preenchidas com zeros\n(representação de porcentagem p.ex: 0.1500. Este valor representa 15%. O valor 1 representa 100%)",
        ),
    ]
    """
    CET – Custo Efetivo Total deve ser expresso na forma de taxa percentual anual e   incorpora todos os encargos e despesas incidentes nas operações de crédito (taxa de juro, mas também tarifas, tributos, seguros e outras despesas cobradas).
    O preenchimento deve respeitar as 4 casas decimais, mesmo que venham preenchidas com zeros
    (representação de porcentagem p.ex: 0.1500. Este valor representa 15%. O valor 1 representa 100%)
    """

    amortization_scheduled: typing_extensions.Annotated[
        FinancingsContractAmortizationScheduled,
        FieldMetadata(alias="amortizationScheduled"),
        pydantic.Field(
            alias="amortizationScheduled",
            description="Sistema de amortização (Vide Enum):\n- SAC (Sistema de Amortização Constante) - É aquele em que o valor da amortização permanece igual até o final. Os juros cobrados sobre o parcelamento não entram nesta conta.\n- PRICE (Sistema Francês de Amortização) - As parcelas são fixas do início ao fim do contrato. Ou seja, todas as parcelas terão o mesmo valor, desde a primeira até a última. Nos primeiros pagamentos, a maior parte do valor da prestação corresponde aos juros. Ao longo do tempo, a taxa de juros vai decrescendo. Como o valor da prestação é fixo, com o passar das parcelas, o valor de amortização vai aumentando.\n- SAM (Sistema de Amortização Misto) - Cada prestação (pagamento) é a média aritmética das prestações respectivas no Sistemas Price e no Sistema de Amortização Constante (SAC).\n- SEM SISTEMA DE AMORTIZAÇÃO",
        ),
    ]
    """
    Sistema de amortização (Vide Enum):
    - SAC (Sistema de Amortização Constante) - É aquele em que o valor da amortização permanece igual até o final. Os juros cobrados sobre o parcelamento não entram nesta conta.
    - PRICE (Sistema Francês de Amortização) - As parcelas são fixas do início ao fim do contrato. Ou seja, todas as parcelas terão o mesmo valor, desde a primeira até a última. Nos primeiros pagamentos, a maior parte do valor da prestação corresponde aos juros. Ao longo do tempo, a taxa de juros vai decrescendo. Como o valor da prestação é fixo, com o passar das parcelas, o valor de amortização vai aumentando.
    - SAM (Sistema de Amortização Misto) - Cada prestação (pagamento) é a média aritmética das prestações respectivas no Sistemas Price e no Sistema de Amortização Constante (SAC).
    - SEM SISTEMA DE AMORTIZAÇÃO
    """

    amortization_scheduled_additional_info: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="amortizationScheduledAdditionalInfo"),
        pydantic.Field(
            alias="amortizationScheduledAdditionalInfo",
            description='Campo obrigatório para complementar a informação relativa à amortização quando selecionada a opção OUTROS.\n[Restrição] Obrigatório para complementar a informação relativa à amortização quando selecionada a opção OUTROS, para os demais casos informar "NA".',
        ),
    ]
    """
    Campo obrigatório para complementar a informação relativa à amortização quando selecionada a opção OUTROS.
    [Restrição] Obrigatório para complementar a informação relativa à amortização quando selecionada a opção OUTROS, para os demais casos informar "NA".
    """

    interest_rates: typing_extensions.Annotated[
        typing.List[FinancingsContractInterestRate],
        FieldMetadata(alias="interestRates"),
        pydantic.Field(alias="interestRates"),
    ]
    contracted_fees: typing_extensions.Annotated[
        typing.List[FinancingsContractFee],
        FieldMetadata(alias="contractedFees"),
        pydantic.Field(alias="contractedFees"),
    ]
    contracted_finance_charges: typing_extensions.Annotated[
        typing.List[FinancingsFinanceCharge],
        FieldMetadata(alias="contractedFinanceCharges"),
        pydantic.Field(
            alias="contractedFinanceCharges", description="Lista que traz os encargos pactuados no contrato"
        ),
    ]
    """
    Lista que traz os encargos pactuados no contrato
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
