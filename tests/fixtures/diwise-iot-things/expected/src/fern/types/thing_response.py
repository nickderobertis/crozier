

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .links import Links
from .meta import Meta
from .resource import Resource
from .thing_response_data import ThingResponseData


class ThingResponse(UniversalBaseModel):
    data: ThingResponseData
    meta: typing.Optional[Meta] = None
    links: typing.Optional[Links] = None
    included: typing.Optional[typing.List[Resource]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
