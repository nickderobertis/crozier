

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .financings_releases import FinancingsReleases


class FinancingsPayments(UniversalBaseModel):
    """
    Conjunto de informações referentes aos pagamentos realizados de uma operação de crédito de adiantamento a depositantes
    """

    paid_instalments: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="paidInstalments"),
        pydantic.Field(
            alias="paidInstalments",
            description="Quantidade total de parcelas pagas do contrato referente à Modalidade de Crédito informada.",
        ),
    ] = None
    """
    Quantidade total de parcelas pagas do contrato referente à Modalidade de Crédito informada.
    """

    contract_outstanding_balance: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="contractOutstandingBalance"),
        pydantic.Field(
            alias="contractOutstandingBalance", description="Valor necessario para o cliente liquidar a dívida."
        ),
    ]
    """
    Valor necessario para o cliente liquidar a dívida.
    """

    releases: typing.List[FinancingsReleases] = pydantic.Field()
    """
    Lista dos pagamentos realizados no período
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
