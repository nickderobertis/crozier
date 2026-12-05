

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancingsWarrantiesWarrantyType(enum.StrEnum):
    """
    Denominação/Identificação do tipo da garantia que avaliza a Modalidade da Operação de Crédito contratada  (Doc 3040, Anexo 12)
    """

    SEM_TIPO_GARANTIA = "SEM_TIPO_GARANTIA"
    CESSAO_DIREITOS_CREDITORIOS = "CESSAO_DIREITOS_CREDITORIOS"
    CAUCAO = "CAUCAO"
    PENHOR = "PENHOR"
    ALIENACAO_FIDUCIARIA = "ALIENACAO_FIDUCIARIA"
    HIPOTECA = "HIPOTECA"
    OPERACOES_GARANTIDAS_PELO_GOVERNO = "OPERACOES_GARANTIDAS_PELO_GOVERNO"
    OUTRAS_GARANTIAS_NAO_FIDEJUSSORIAS = "OUTRAS_GARANTIAS_NAO_FIDEJUSSORIAS"
    SEGUROS_ASSEMELHADOS = "SEGUROS_ASSEMELHADOS"
    GARANTIA_FIDEJUSSORIA = "GARANTIA_FIDEJUSSORIA"
    BENS_ARRENDADOS = "BENS_ARRENDADOS"
    GARANTIAS_INTERNACIONAIS = "GARANTIAS_INTERNACIONAIS"
    OPERACOES_GARANTIDAS_OUTRAS_ENTIDADES = "OPERACOES_GARANTIDAS_OUTRAS_ENTIDADES"
    ACORDOS_COMPENSACAO = "ACORDOS_COMPENSACAO"

    def visit(
        self,
        sem_tipo_garantia: typing.Callable[[], T_Result],
        cessao_direitos_creditorios: typing.Callable[[], T_Result],
        caucao: typing.Callable[[], T_Result],
        penhor: typing.Callable[[], T_Result],
        alienacao_fiduciaria: typing.Callable[[], T_Result],
        hipoteca: typing.Callable[[], T_Result],
        operacoes_garantidas_pelo_governo: typing.Callable[[], T_Result],
        outras_garantias_nao_fidejussorias: typing.Callable[[], T_Result],
        seguros_assemelhados: typing.Callable[[], T_Result],
        garantia_fidejussoria: typing.Callable[[], T_Result],
        bens_arrendados: typing.Callable[[], T_Result],
        garantias_internacionais: typing.Callable[[], T_Result],
        operacoes_garantidas_outras_entidades: typing.Callable[[], T_Result],
        acordos_compensacao: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FinancingsWarrantiesWarrantyType.SEM_TIPO_GARANTIA:
            return sem_tipo_garantia()
        if self is FinancingsWarrantiesWarrantyType.CESSAO_DIREITOS_CREDITORIOS:
            return cessao_direitos_creditorios()
        if self is FinancingsWarrantiesWarrantyType.CAUCAO:
            return caucao()
        if self is FinancingsWarrantiesWarrantyType.PENHOR:
            return penhor()
        if self is FinancingsWarrantiesWarrantyType.ALIENACAO_FIDUCIARIA:
            return alienacao_fiduciaria()
        if self is FinancingsWarrantiesWarrantyType.HIPOTECA:
            return hipoteca()
        if self is FinancingsWarrantiesWarrantyType.OPERACOES_GARANTIDAS_PELO_GOVERNO:
            return operacoes_garantidas_pelo_governo()
        if self is FinancingsWarrantiesWarrantyType.OUTRAS_GARANTIAS_NAO_FIDEJUSSORIAS:
            return outras_garantias_nao_fidejussorias()
        if self is FinancingsWarrantiesWarrantyType.SEGUROS_ASSEMELHADOS:
            return seguros_assemelhados()
        if self is FinancingsWarrantiesWarrantyType.GARANTIA_FIDEJUSSORIA:
            return garantia_fidejussoria()
        if self is FinancingsWarrantiesWarrantyType.BENS_ARRENDADOS:
            return bens_arrendados()
        if self is FinancingsWarrantiesWarrantyType.GARANTIAS_INTERNACIONAIS:
            return garantias_internacionais()
        if self is FinancingsWarrantiesWarrantyType.OPERACOES_GARANTIDAS_OUTRAS_ENTIDADES:
            return operacoes_garantidas_outras_entidades()
        if self is FinancingsWarrantiesWarrantyType.ACORDOS_COMPENSACAO:
            return acordos_compensacao()
