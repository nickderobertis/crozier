

import typing

EnumProductSubType = typing.Union[
    typing.Literal[
        "AQUISICAO_BENS_VEICULOS_AUTOMOTORES",
        "AQUISICAO_BENS_OUTROS_BENS",
        "MICROCREDITO",
        "CUSTEIO",
        "INVESTIMENTO",
        "INDUSTRIALIZACAO",
        "COMERCIALIZACAO",
        "FINANCIAMENTO_HABITACIONAL_SFH",
        "FINANCIAMENTO_HABITACIONAL_EXCETO_SFH",
    ],
    typing.Any,
]
