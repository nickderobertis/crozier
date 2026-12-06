

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .financings_contract_interest_rate_calculation import FinancingsContractInterestRateCalculation
from .financings_contract_interest_rate_interest_rate_type import FinancingsContractInterestRateInterestRateType
from .financings_contract_interest_rate_referential_rate_indexer_sub_type import (
    FinancingsContractInterestRateReferentialRateIndexerSubType,
)
from .financings_contract_interest_rate_referential_rate_indexer_type import (
    FinancingsContractInterestRateReferentialRateIndexerType,
)
from .financings_contract_interest_rate_tax_periodicity import FinancingsContractInterestRateTaxPeriodicity
from .financings_contract_interest_rate_tax_type import FinancingsContractInterestRateTaxType


class FinancingsContractInterestRate(UniversalBaseModel):
    """
    Objeto que traz o conjunto de informações necessárias para demonstrar a composição das taxas de juros remuneratórios da Modalidade de crédito
    """

    tax_type: typing_extensions.Annotated[
        FinancingsContractInterestRateTaxType,
        FieldMetadata(alias="taxType"),
        pydantic.Field(
            alias="taxType",
            description='"Tipo de Taxa (vide  Enum)\n- NOMINAL (taxa nominal é uma taxa de juros em que a unidade referencial não coincide com a unidade de tempo da capitalização. Ela é sempre fornecida em termos anuais, e seus períodos de capitalização podem ser diários, mensais, trimestrais ou semestrais. p.ex. Uma taxa de 12% ao ano com capitalização mensal)\n- EFETIVA (É a taxa de juros em que a unidade referencial coincide com a unidade de tempo da capitalização. Como as unidades de medida de tempo da taxa de juros e dos períodos de capitalização são iguais, usa-se exemplos simples como 1% ao mês, 60% ao ano)"',
        ),
    ]
    """
    "Tipo de Taxa (vide  Enum)
    - NOMINAL (taxa nominal é uma taxa de juros em que a unidade referencial não coincide com a unidade de tempo da capitalização. Ela é sempre fornecida em termos anuais, e seus períodos de capitalização podem ser diários, mensais, trimestrais ou semestrais. p.ex. Uma taxa de 12% ao ano com capitalização mensal)
    - EFETIVA (É a taxa de juros em que a unidade referencial coincide com a unidade de tempo da capitalização. Como as unidades de medida de tempo da taxa de juros e dos períodos de capitalização são iguais, usa-se exemplos simples como 1% ao mês, 60% ao ano)"
    """

    interest_rate_type: typing_extensions.Annotated[
        FinancingsContractInterestRateInterestRateType,
        FieldMetadata(alias="interestRateType"),
        pydantic.Field(
            alias="interestRateType",
            description='"Tipo de Juros  (vide  Enum)\n- SIMPLES (aplicada/cobrada sempre sobre o capital inicial, que é o valor emprestado/investido. Não há cobrança de juros sobre juros acumulados no(s) período(s) anterior(es). Exemplo: em um empréstimo de R$1.000, com taxa de juros simples de 8% a.a., com duração de 2 anos, o total de juros será R$80 no primeiro ano e R$ 80 no segundo ano. Ao final do contrato, o tomador irá devolver o principal e os juros simples de cada ano: R$1.000+R$80+R$80=R$1.160)\n- COMPOSTO (para cada período do contrato (diário, mensal, anual etc.), há um “novo capital” para a cobrança da taxa de juros contratada. Esse “novo capital” é a soma do capital e do juro cobrado no período anterior. Exemplo: em um empréstimo de R$1.000, com taxa de juros composta de 8% a.a., com duração de 2 anos, o total de juros será R$80 no primeiro ano. No segundo ano, os juros vão ser somados ao capital (R$1.000 + R$ 80 = R$ 1.080), resultando em juros de R$ 86 (8%de R$ 1.080))"',
        ),
    ]
    """
    "Tipo de Juros  (vide  Enum)
    - SIMPLES (aplicada/cobrada sempre sobre o capital inicial, que é o valor emprestado/investido. Não há cobrança de juros sobre juros acumulados no(s) período(s) anterior(es). Exemplo: em um empréstimo de R$1.000, com taxa de juros simples de 8% a.a., com duração de 2 anos, o total de juros será R$80 no primeiro ano e R$ 80 no segundo ano. Ao final do contrato, o tomador irá devolver o principal e os juros simples de cada ano: R$1.000+R$80+R$80=R$1.160)
    - COMPOSTO (para cada período do contrato (diário, mensal, anual etc.), há um “novo capital” para a cobrança da taxa de juros contratada. Esse “novo capital” é a soma do capital e do juro cobrado no período anterior. Exemplo: em um empréstimo de R$1.000, com taxa de juros composta de 8% a.a., com duração de 2 anos, o total de juros será R$80 no primeiro ano. No segundo ano, os juros vão ser somados ao capital (R$1.000 + R$ 80 = R$ 1.080), resultando em juros de R$ 86 (8%de R$ 1.080))"
    """

    tax_periodicity: typing_extensions.Annotated[
        FinancingsContractInterestRateTaxPeriodicity,
        FieldMetadata(alias="taxPeriodicity"),
        pydantic.Field(
            alias="taxPeriodicity", description='"Periodicidade da taxa . (Vide  Enum)\na.m - ao mês\na.a. - ao ano"'
        ),
    ]
    """
    "Periodicidade da taxa . (Vide  Enum)
    a.m - ao mês
    a.a. - ao ano"
    """

    calculation: FinancingsContractInterestRateCalculation = pydantic.Field()
    """
    Base de cálculo
    """

    referential_rate_indexer_type: typing_extensions.Annotated[
        FinancingsContractInterestRateReferentialRateIndexerType,
        FieldMetadata(alias="referentialRateIndexerType"),
        pydantic.Field(
            alias="referentialRateIndexerType",
            description='"Tipos de taxas referenciais ou indexadores, conforme Anexo 5: Taxa referencial ou Indexador (Indx), do Documento 3040"',
        ),
    ]
    """
    "Tipos de taxas referenciais ou indexadores, conforme Anexo 5: Taxa referencial ou Indexador (Indx), do Documento 3040"
    """

    referential_rate_indexer_sub_type: typing_extensions.Annotated[
        typing.Optional[FinancingsContractInterestRateReferentialRateIndexerSubType],
        FieldMetadata(alias="referentialRateIndexerSubType"),
        pydantic.Field(
            alias="referentialRateIndexerSubType",
            description='"Sub tipos de taxas referenciais ou indexadores, conforme Anexo 5: Taxa referencial ou Indexador (Indx), do Documento 3040"',
        ),
    ] = None
    """
    "Sub tipos de taxas referenciais ou indexadores, conforme Anexo 5: Taxa referencial ou Indexador (Indx), do Documento 3040"
    """

    referential_rate_indexer_additional_info: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="referentialRateIndexerAdditionalInfo"),
        pydantic.Field(
            alias="referentialRateIndexerAdditionalInfo",
            description="Campo livre para complementar a informação relativa ao Tipo de taxa referencial ou indexador.\n[Restrição] Obrigatório para complementar a informação relativa ao Tipo de taxa referencial ou indexador, quando selecionada o tipo ou subtipo OUTRO.",
        ),
    ] = None
    """
    Campo livre para complementar a informação relativa ao Tipo de taxa referencial ou indexador.
    [Restrição] Obrigatório para complementar a informação relativa ao Tipo de taxa referencial ou indexador, quando selecionada o tipo ou subtipo OUTRO.
    """

    pre_fixed_rate: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="preFixedRate"),
        pydantic.Field(
            alias="preFixedRate",
            description="Taxa pré fixada aplicada sob o contrato da modalidade crédito.\np.ex. 0.0045. O preenchimento deve respeitar as 4 casas decimais, mesmo que venham preenchidas com zeros\n(representação de porcentagem p.ex: 0.1500. Este valor representa 15%. O valor 1 representa 100%)",
        ),
    ]
    """
    Taxa pré fixada aplicada sob o contrato da modalidade crédito.
    p.ex. 0.0045. O preenchimento deve respeitar as 4 casas decimais, mesmo que venham preenchidas com zeros
    (representação de porcentagem p.ex: 0.1500. Este valor representa 15%. O valor 1 representa 100%)
    """

    post_fixed_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="postFixedRate"),
        pydantic.Field(
            alias="postFixedRate",
            description="Taxa pós fixada aplicada sob o contrato da modalidade crédito.\np.ex. 0.0045 .O preenchimento deve respeitar as 4 casas decimais, mesmo que venham preenchidas com zeros\n(representação de porcentagem p.ex: 0.1500. Este valor representa 15%. O valor 1 representa 100%)",
        ),
    ] = None
    """
    Taxa pós fixada aplicada sob o contrato da modalidade crédito.
    p.ex. 0.0045 .O preenchimento deve respeitar as 4 casas decimais, mesmo que venham preenchidas com zeros
    (representação de porcentagem p.ex: 0.1500. Este valor representa 15%. O valor 1 representa 100%)
    """

    additional_info: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="additionalInfo"),
        pydantic.Field(
            alias="additionalInfo",
            description='Texto com informações adicionais sobre a composição das taxas de juros pactuadas.\n[Restrição] Caso a instituição não possua a informação para compartilhamento, informar "NA".',
        ),
    ]
    """
    Texto com informações adicionais sobre a composição das taxas de juros pactuadas.
    [Restrição] Caso a instituição não possua a informação para compartilhamento, informar "NA".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
