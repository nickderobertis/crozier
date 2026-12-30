

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pa_localized_text import PaLocalizedText
from .pa_parameter import PaParameter
from .virtual_pa_model_category import VirtualPaModelCategory


class VirtualPaModel(UniversalBaseModel):
    category: VirtualPaModelCategory
    description: PaLocalizedText
    equations: typing.List[str]
    equations_latex: typing.Optional[typing.List[str]] = None
    limitations: PaLocalizedText
    model_id: str
    name: PaLocalizedText
    parameters: typing.List[PaParameter]
    references: typing.List[str]
    technology: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
