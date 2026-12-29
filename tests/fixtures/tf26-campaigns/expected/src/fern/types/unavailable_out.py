

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UnavailableOut(UniversalBaseModel):
    """
    A bank absent from a ranking, and why.

    `why` is one of not_offered | maintenance | declined | error. Four distinct
    states, kept distinct: "no bank offers this" and "we could not reach anyone"
    are opposite answers.
    """

    bank: str
    why: str
    detail: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
