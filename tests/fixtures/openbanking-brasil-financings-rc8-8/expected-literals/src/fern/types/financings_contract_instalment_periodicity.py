

import typing

FinancingsContractInstalmentPeriodicity = typing.Union[
    typing.Literal[
        "SEM_PERIODICIDADE_REGULAR",
        "SEMANAL",
        "QUINZENAL",
        "MENSAL",
        "BIMESTRAL",
        "TRIMESTRAL",
        "SEMESTRAL",
        "ANUAL",
        "OUTROS",
    ],
    typing.Any,
]
