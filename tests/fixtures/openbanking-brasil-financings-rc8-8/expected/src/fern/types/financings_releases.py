

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .financings_over_parcel import FinancingsOverParcel


class FinancingsReleases(UniversalBaseModel):
    """
    Lista dos pagamentos realizados no período
    """

    payment_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="paymentId"),
        pydantic.Field(
            alias="paymentId",
            description="Identificador de pagamento de responsabilidade de cada Instituição transmissora.",
        ),
    ] = None
    """
    Identificador de pagamento de responsabilidade de cada Instituição transmissora.
    """

    is_over_parcel_payment: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isOverParcelPayment"),
        pydantic.Field(
            alias="isOverParcelPayment", description="Identifica se é um pagamento pactuado (false) ou avulso (true)."
        ),
    ]
    """
    Identifica se é um pagamento pactuado (false) ou avulso (true).
    """

    instalment_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="instalmentId"),
        pydantic.Field(
            alias="instalmentId",
            description="Identificador de parcela, de responsabilidade de cada Instituição transmissora.",
        ),
    ]
    """
    Identificador de parcela, de responsabilidade de cada Instituição transmissora.
    """

    paid_date: typing_extensions.Annotated[
        dt.date,
        FieldMetadata(alias="paidDate"),
        pydantic.Field(
            alias="paidDate",
            description="Data efetiva do pagamento referente ao contrato da modalidade de crédito consultada, conforme especificação RFC-3339. p.ex. 2014-03-19",
        ),
    ]
    """
    Data efetiva do pagamento referente ao contrato da modalidade de crédito consultada, conforme especificação RFC-3339. p.ex. 2014-03-19
    """

    currency: str = pydantic.Field()
    """
    Moeda referente ao valor monetário informado, segundo modelo ISO-4217. p.ex. 'BRL'.
    Todos os valores monetários informados estão representados com a moeda vigente do Brasil.
    """

    paid_amount: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="paidAmount"),
        pydantic.Field(
            alias="paidAmount",
            description="Valor do pagamento referente ao  contrato da modalidade de crédito consultada.\nExpresso em valor monetário com até 4 casas decimais.",
        ),
    ]
    """
    Valor do pagamento referente ao  contrato da modalidade de crédito consultada.
    Expresso em valor monetário com até 4 casas decimais.
    """

    over_parcel: typing_extensions.Annotated[
        FinancingsOverParcel, FieldMetadata(alias="overParcel"), pydantic.Field(alias="overParcel")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
