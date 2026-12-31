

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .family_situation_civil_status import FamilySituationCivilStatus


class FamilySituation(UniversalBaseModel):
    id: typing.Optional[int] = None
    employee_id: typing.Optional[int] = None
    civil_status: typing.Optional[FamilySituationCivilStatus] = None
    number_of_dependants: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
