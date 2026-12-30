

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BulkResponseDeleted(UniversalBaseModel):
    alters: typing.Optional[int] = None
    users: typing.Optional[int] = None
    relationships: typing.Optional[int] = None
    affiliations: typing.Optional[int] = None
    subsystems: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
