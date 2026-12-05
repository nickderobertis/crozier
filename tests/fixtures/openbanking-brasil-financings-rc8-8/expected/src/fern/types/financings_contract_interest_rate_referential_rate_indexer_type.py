

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancingsContractInterestRateReferentialRateIndexerType(enum.StrEnum):
    """
    "Tipos de taxas referenciais ou indexadores, conforme Anexo 5: Taxa referencial ou Indexador (Indx), do Documento 3040"
    """

    SEM_TIPO_INDEXADOR = "SEM_TIPO_INDEXADOR"
    PRE_FIXADO = "PRE_FIXADO"
    POS_FIXADO = "POS_FIXADO"
    FLUTUANTES = "FLUTUANTES"
    INDICES_PRECOS = "INDICES_PRECOS"
    CREDITO_RURAL = "CREDITO_RURAL"
    OUTROS_INDEXADORES = "OUTROS_INDEXADORES"

    def visit(
        self,
        sem_tipo_indexador: typing.Callable[[], T_Result],
        pre_fixado: typing.Callable[[], T_Result],
        pos_fixado: typing.Callable[[], T_Result],
        flutuantes: typing.Callable[[], T_Result],
        indices_precos: typing.Callable[[], T_Result],
        credito_rural: typing.Callable[[], T_Result],
        outros_indexadores: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FinancingsContractInterestRateReferentialRateIndexerType.SEM_TIPO_INDEXADOR:
            return sem_tipo_indexador()
        if self is FinancingsContractInterestRateReferentialRateIndexerType.PRE_FIXADO:
            return pre_fixado()
        if self is FinancingsContractInterestRateReferentialRateIndexerType.POS_FIXADO:
            return pos_fixado()
        if self is FinancingsContractInterestRateReferentialRateIndexerType.FLUTUANTES:
            return flutuantes()
        if self is FinancingsContractInterestRateReferentialRateIndexerType.INDICES_PRECOS:
            return indices_precos()
        if self is FinancingsContractInterestRateReferentialRateIndexerType.CREDITO_RURAL:
            return credito_rural()
        if self is FinancingsContractInterestRateReferentialRateIndexerType.OUTROS_INDEXADORES:
            return outros_indexadores()
