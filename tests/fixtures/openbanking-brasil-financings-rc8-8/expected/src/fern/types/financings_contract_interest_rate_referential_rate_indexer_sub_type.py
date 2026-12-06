

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancingsContractInterestRateReferentialRateIndexerSubType(enum.StrEnum):
    """
    "Sub tipos de taxas referenciais ou indexadores, conforme Anexo 5: Taxa referencial ou Indexador (Indx), do Documento 3040"
    """

    SEM_SUB_TIPO_INDEXADOR = "SEM_SUB_TIPO_INDEXADOR"
    PRE_FIXADO = "PRE_FIXADO"
    TR_TBF = "TR_TBF"
    TJLP = "TJLP"
    LIBOR = "LIBOR"
    TLP = "TLP"
    OUTRAS_TAXAS_POS_FIXADAS = "OUTRAS_TAXAS_POS_FIXADAS"
    CDI = "CDI"
    SELIC = "SELIC"
    OUTRAS_TAXAS_FLUTUANTES = "OUTRAS_TAXAS_FLUTUANTES"
    IGPM = "IGPM"
    IPCA = "IPCA"
    IPCC = "IPCC"
    OUTROS_INDICES_PRECO = "OUTROS_INDICES_PRECO"
    TCR_PRE = "TCR_PRE"
    TCR_POS = "TCR_POS"
    TRFC_PRE = "TRFC_PRE"
    TRFC_POS = "TRFC_POS"
    OUTROS_INDEXADORES = "OUTROS_INDEXADORES"

    def visit(
        self,
        sem_sub_tipo_indexador: typing.Callable[[], T_Result],
        pre_fixado: typing.Callable[[], T_Result],
        tr_tbf: typing.Callable[[], T_Result],
        tjlp: typing.Callable[[], T_Result],
        libor: typing.Callable[[], T_Result],
        tlp: typing.Callable[[], T_Result],
        outras_taxas_pos_fixadas: typing.Callable[[], T_Result],
        cdi: typing.Callable[[], T_Result],
        selic: typing.Callable[[], T_Result],
        outras_taxas_flutuantes: typing.Callable[[], T_Result],
        igpm: typing.Callable[[], T_Result],
        ipca: typing.Callable[[], T_Result],
        ipcc: typing.Callable[[], T_Result],
        outros_indices_preco: typing.Callable[[], T_Result],
        tcr_pre: typing.Callable[[], T_Result],
        tcr_pos: typing.Callable[[], T_Result],
        trfc_pre: typing.Callable[[], T_Result],
        trfc_pos: typing.Callable[[], T_Result],
        outros_indexadores: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.SEM_SUB_TIPO_INDEXADOR:
            return sem_sub_tipo_indexador()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.PRE_FIXADO:
            return pre_fixado()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.TR_TBF:
            return tr_tbf()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.TJLP:
            return tjlp()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.LIBOR:
            return libor()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.TLP:
            return tlp()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.OUTRAS_TAXAS_POS_FIXADAS:
            return outras_taxas_pos_fixadas()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.CDI:
            return cdi()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.SELIC:
            return selic()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.OUTRAS_TAXAS_FLUTUANTES:
            return outras_taxas_flutuantes()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.IGPM:
            return igpm()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.IPCA:
            return ipca()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.IPCC:
            return ipcc()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.OUTROS_INDICES_PRECO:
            return outros_indices_preco()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.TCR_PRE:
            return tcr_pre()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.TCR_POS:
            return tcr_pos()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.TRFC_PRE:
            return trfc_pre()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.TRFC_POS:
            return trfc_pos()
        if self is FinancingsContractInterestRateReferentialRateIndexerSubType.OUTROS_INDEXADORES:
            return outros_indexadores()
