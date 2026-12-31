

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Code(UniversalBaseModel):
    id: typing.Optional[int] = None
    codeable_id: typing.Optional[int] = None
    integration: typing.Optional[str] = None
    codeable_type: typing.Optional[str] = None
    code: typing.Optional[str] = None
    company_id: typing.Optional[int] = None
    forfait_jours: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
