

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ExportQuery(UniversalBaseModel):
    """
    导出查询参数
    """

    created_after: typing.Optional[str] = None
    created_before: typing.Optional[str] = None
    only_active: typing.Optional[bool] = None
    only_expired: typing.Optional[bool] = None
    search: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
