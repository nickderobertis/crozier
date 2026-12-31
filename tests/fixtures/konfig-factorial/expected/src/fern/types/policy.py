

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Policy(UniversalBaseModel):
    id: typing.Optional[int] = None
    main: typing.Optional[bool] = None
    name: typing.Optional[str] = None
    default_allowance_id: typing.Optional[int] = None
    description: typing.Optional[str] = None
    allowance_incidences: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
