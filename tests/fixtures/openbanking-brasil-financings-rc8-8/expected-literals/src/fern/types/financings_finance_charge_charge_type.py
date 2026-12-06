

import typing

FinancingsFinanceChargeChargeType = typing.Union[
    typing.Literal[
        "JUROS_REMUNERATORIOS_POR_ATRASO",
        "MULTA_ATRASO_PAGAMENTO",
        "JUROS_MORA_ATRASO",
        "IOF_CONTRATACAO",
        "IOF_POR_ATRASO",
        "SEM_ENCARGO",
        "OUTROS",
    ],
    typing.Any,
]
