

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnumProductSubType(enum.StrEnum):
    """
    "Sub tipo da modalidades de crédito contratadas, conforme  circular 4.015 e descrição do DOC3040 do SCR). (Vide Enum)
    Aquisição de bens veículos automotores, Aquisição de bens de outros bens, Microcrédito, Custeio, Investimento, Industrialização, Comercialização, Financiamento habitacional SFH e Financiamento habitacional exceto SFH"
    """

    AQUISICAO_BENS_VEICULOS_AUTOMOTORES = "AQUISICAO_BENS_VEICULOS_AUTOMOTORES"
    AQUISICAO_BENS_OUTROS_BENS = "AQUISICAO_BENS_OUTROS_BENS"
    MICROCREDITO = "MICROCREDITO"
    CUSTEIO = "CUSTEIO"
    INVESTIMENTO = "INVESTIMENTO"
    INDUSTRIALIZACAO = "INDUSTRIALIZACAO"
    COMERCIALIZACAO = "COMERCIALIZACAO"
    FINANCIAMENTO_HABITACIONAL_SFH = "FINANCIAMENTO_HABITACIONAL_SFH"
    FINANCIAMENTO_HABITACIONAL_EXCETO_SFH = "FINANCIAMENTO_HABITACIONAL_EXCETO_SFH"

    def visit(
        self,
        aquisicao_bens_veiculos_automotores: typing.Callable[[], T_Result],
        aquisicao_bens_outros_bens: typing.Callable[[], T_Result],
        microcredito: typing.Callable[[], T_Result],
        custeio: typing.Callable[[], T_Result],
        investimento: typing.Callable[[], T_Result],
        industrializacao: typing.Callable[[], T_Result],
        comercializacao: typing.Callable[[], T_Result],
        financiamento_habitacional_sfh: typing.Callable[[], T_Result],
        financiamento_habitacional_exceto_sfh: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnumProductSubType.AQUISICAO_BENS_VEICULOS_AUTOMOTORES:
            return aquisicao_bens_veiculos_automotores()
        if self is EnumProductSubType.AQUISICAO_BENS_OUTROS_BENS:
            return aquisicao_bens_outros_bens()
        if self is EnumProductSubType.MICROCREDITO:
            return microcredito()
        if self is EnumProductSubType.CUSTEIO:
            return custeio()
        if self is EnumProductSubType.INVESTIMENTO:
            return investimento()
        if self is EnumProductSubType.INDUSTRIALIZACAO:
            return industrializacao()
        if self is EnumProductSubType.COMERCIALIZACAO:
            return comercializacao()
        if self is EnumProductSubType.FINANCIAMENTO_HABITACIONAL_SFH:
            return financiamento_habitacional_sfh()
        if self is EnumProductSubType.FINANCIAMENTO_HABITACIONAL_EXCETO_SFH:
            return financiamento_habitacional_exceto_sfh()
