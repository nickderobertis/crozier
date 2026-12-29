

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .version_meta import VersionMeta


class EventVersionRegistrySummary(UniversalBaseModel):
    """
    Summary of an event's version timeline returned by
    `GET /v1/events/{event_name}/versions`.
    """

    event_name: str
    latest: str = pydantic.Field()
    """
    The newest registered version.
    """

    versions: typing.List[VersionMeta] = pydantic.Field()
    """
    Full version timeline, ordered oldest → newest.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
