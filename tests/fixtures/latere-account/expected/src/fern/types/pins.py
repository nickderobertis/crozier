

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Pins(UniversalBaseModel):
    """
    The sessions, apps and projects the person pinned in the token's context. Each context keeps its own pins.
    """

    apps: typing.List[str] = pydantic.Field()
    """
    The apps' ids, in the order they were pinned.
    """

    max_apps: int = pydantic.Field()
    """
    The most apps a context holds pinned.
    """

    max_projects: int = pydantic.Field()
    """
    The most projects a context holds pinned.
    """

    max_sessions: int = pydantic.Field()
    """
    The most sessions a context holds pinned.
    """

    projects: typing.List[str] = pydantic.Field()
    """
    The projects' ids, in the order they were pinned.
    """

    sessions: typing.List[str] = pydantic.Field()
    """
    The sessions' ids, in the order they were pinned.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
