

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.meta import Meta
from ...types.policy import Policy


class GetInterceptorsInterceptorIdPoliciesResponse(UniversalBaseModel):
    meta: typing.Optional[Meta] = None
    policies: typing.Optional[typing.List[Policy]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
