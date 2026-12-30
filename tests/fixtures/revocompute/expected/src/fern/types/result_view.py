

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .result_view_plugin import ResultViewPlugin
from .result_view_role import ResultViewRole


class ResultView(UniversalBaseModel):
    id: str
    plugin: ResultViewPlugin
    role: ResultViewRole
    title: str
    description: typing.Optional[str] = None
    sources: typing.Dict[str, typing.List[str]]
    mapping: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
