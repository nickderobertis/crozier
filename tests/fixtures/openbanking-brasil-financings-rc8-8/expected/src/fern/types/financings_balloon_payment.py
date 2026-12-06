

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FinancingsBalloonPayment(UniversalBaseModel):
    """
    Lista que traz as datas de vencimento e valor das parcelas não regulares  do contrato da modalidade de crédito consultada.
    """

    due_date: typing_extensions.Annotated[
        dt.date,
        FieldMetadata(alias="dueDate"),
        pydantic.Field(
            alias="dueDate",
            description="Data de vencimento da parcela não regular  a vencer do contrato da modalidade de crédito consultada, conforme especificação RFC-3339. p.ex. 2014-03-19",
        ),
    ]
    """
    Data de vencimento da parcela não regular  a vencer do contrato da modalidade de crédito consultada, conforme especificação RFC-3339. p.ex. 2014-03-19
    """

    currency: str = pydantic.Field()
    """
    Moeda referente ao valor monetário informado, segundo modelo ISO-4217. p.ex. 'BRL' 
    Todos os valores monetários informados estão representados com a moeda vigente do Brasil
    """

    amount: typing.Optional[float] = pydantic.Field(default=None)
    """
    Valor monetário da parcela não regular a vencer. Expresso em valor monetário com 4 casas decimais.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
