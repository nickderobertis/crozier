

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .thread import Thread


class EditorReport(UniversalBaseModel):
    """
    Editor agent (OpenAI) — line-edit critique. Critique only, never rewrites.
    """

    overall: str
    threads: typing.Optional[typing.List[Thread]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
