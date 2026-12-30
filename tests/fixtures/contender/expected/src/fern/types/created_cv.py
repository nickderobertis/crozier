

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tailored_cv import TailoredCv


class CreatedCv(UniversalBaseModel):
    """
    Result of persisting a tailored CV: its server-generated id + the derived CV.
    """

    cv: TailoredCv
    id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
