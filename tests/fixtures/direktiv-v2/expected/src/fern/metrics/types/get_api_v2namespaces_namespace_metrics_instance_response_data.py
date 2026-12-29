

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetApiV2NamespacesNamespaceMetricsInstanceResponseData(UniversalBaseModel):
    complete: typing.Optional[float] = None
    failed: typing.Optional[float] = None
    cancelled: typing.Optional[float] = None
    crashed: typing.Optional[float] = None
    pending: typing.Optional[float] = None
    total: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
