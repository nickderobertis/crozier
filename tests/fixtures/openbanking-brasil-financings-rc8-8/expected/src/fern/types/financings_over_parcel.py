

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .financings_charge_over_parcel import FinancingsChargeOverParcel
from .financings_fee_over_parcel import FinancingsFeeOverParcel


class FinancingsOverParcel(UniversalBaseModel):
    """
    Objeto das tarifas e encargos que foram pagos fora da parcela.
    """

    fees: typing.List[FinancingsFeeOverParcel] = pydantic.Field()
    """
    Lista das tarifas que foram pagas fora da parcela, só para pagamento avulso.
    """

    charges: typing.List[FinancingsChargeOverParcel] = pydantic.Field()
    """
    Lista dos encargos que foram pagos fora da parcela.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
