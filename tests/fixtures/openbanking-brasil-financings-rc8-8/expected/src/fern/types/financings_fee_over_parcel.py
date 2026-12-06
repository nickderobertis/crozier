

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FinancingsFeeOverParcel(UniversalBaseModel):
    fee_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="feeName"),
        pydantic.Field(alias="feeName", description="Denominação da Tarifa pactuada"),
    ]
    """
    Denominação da Tarifa pactuada
    """

    fee_code: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="feeCode"),
        pydantic.Field(alias="feeCode", description="Sigla identificadora da tarifa pactuada"),
    ]
    """
    Sigla identificadora da tarifa pactuada
    """

    fee_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="feeAmount"),
        pydantic.Field(
            alias="feeAmount",
            description="Valor monetário da tarifa pactuada no contrato.\n[Restrição] Preenchimento obrigatório quando a forma de cobrança for: Mínimo, Máximo ou Fixo",
        ),
    ] = None
    """
    Valor monetário da tarifa pactuada no contrato.
    [Restrição] Preenchimento obrigatório quando a forma de cobrança for: Mínimo, Máximo ou Fixo
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
