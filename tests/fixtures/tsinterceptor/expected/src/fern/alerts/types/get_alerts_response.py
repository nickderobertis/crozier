

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.alert import Alert
from ...types.meta import Meta
from ...types.pagination import Pagination


class GetAlertsResponse(UniversalBaseModel):
    meta: typing.Optional[Meta] = None
    alerts: typing.Optional[typing.List[Alert]] = None
    pagination: typing.Optional[Pagination] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
