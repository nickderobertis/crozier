

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancingsContractAmortizationScheduled(enum.StrEnum):
    """
    Sistema de amortização (Vide Enum):
    - SAC (Sistema de Amortização Constante) - É aquele em que o valor da amortização permanece igual até o final. Os juros cobrados sobre o parcelamento não entram nesta conta.
    - PRICE (Sistema Francês de Amortização) - As parcelas são fixas do início ao fim do contrato. Ou seja, todas as parcelas terão o mesmo valor, desde a primeira até a última. Nos primeiros pagamentos, a maior parte do valor da prestação corresponde aos juros. Ao longo do tempo, a taxa de juros vai decrescendo. Como o valor da prestação é fixo, com o passar das parcelas, o valor de amortização vai aumentando.
    - SAM (Sistema de Amortização Misto) - Cada prestação (pagamento) é a média aritmética das prestações respectivas no Sistemas Price e no Sistema de Amortização Constante (SAC).
    - SEM SISTEMA DE AMORTIZAÇÃO
    """

    SAC = "SAC"
    PRICE = "PRICE"
    SAM = "SAM"
    SEM_SISTEMA_AMORTIZACAO = "SEM_SISTEMA_AMORTIZACAO"
    OUTROS = "OUTROS"

    def visit(
        self,
        sac: typing.Callable[[], T_Result],
        price: typing.Callable[[], T_Result],
        sam: typing.Callable[[], T_Result],
        sem_sistema_amortizacao: typing.Callable[[], T_Result],
        outros: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FinancingsContractAmortizationScheduled.SAC:
            return sac()
        if self is FinancingsContractAmortizationScheduled.PRICE:
            return price()
        if self is FinancingsContractAmortizationScheduled.SAM:
            return sam()
        if self is FinancingsContractAmortizationScheduled.SEM_SISTEMA_AMORTIZACAO:
            return sem_sistema_amortizacao()
        if self is FinancingsContractAmortizationScheduled.OUTROS:
            return outros()
