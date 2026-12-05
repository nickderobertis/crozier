

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .financings_warranties_warranty_sub_type import FinancingsWarrantiesWarrantySubType
from .financings_warranties_warranty_type import FinancingsWarrantiesWarrantyType


class FinancingsWarranties(UniversalBaseModel):
    """
    Conjunto de informações referentes à identificação da operação de crédito de financiamento.
    """

    currency: str = pydantic.Field()
    """
    Moeda referente ao valor da garantia, segundo modelo ISO-4217. p.ex. 'BRL'. Todos os valores monetários informados estão representados com a moeda vigente do Brasil
    """

    warranty_type: typing_extensions.Annotated[
        FinancingsWarrantiesWarrantyType,
        FieldMetadata(alias="warrantyType"),
        pydantic.Field(
            alias="warrantyType",
            description="Denominação/Identificação do tipo da garantia que avaliza a Modalidade da Operação de Crédito contratada  (Doc 3040, Anexo 12)",
        ),
    ]
    """
    Denominação/Identificação do tipo da garantia que avaliza a Modalidade da Operação de Crédito contratada  (Doc 3040, Anexo 12)
    """

    warranty_sub_type: typing_extensions.Annotated[
        FinancingsWarrantiesWarrantySubType,
        FieldMetadata(alias="warrantySubType"),
        pydantic.Field(
            alias="warrantySubType",
            description="Denominação/Identificação do sub tipo da garantia que avaliza a Modalidade da Operação de Crédito contratada (Doc 3040, Anexo 12).",
        ),
    ]
    """
    Denominação/Identificação do sub tipo da garantia que avaliza a Modalidade da Operação de Crédito contratada (Doc 3040, Anexo 12).
    """

    warranty_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="warrantyAmount"),
        pydantic.Field(
            alias="warrantyAmount",
            description="Valor original da garantia. Valor monetário, expresso com até 4 casas decimais.",
        ),
    ] = None
    """
    Valor original da garantia. Valor monetário, expresso com até 4 casas decimais.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
