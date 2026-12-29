

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VeyruCaseStageDto(UniversalBaseModel):
    """
    One stage of a Veyru case with symptoms and the expected procedure.
    """

    motif_name: str
    observable_symptoms: str
    treatment_motif_name: str
    judge_expected_actions: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
