

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VersionChangeSet(UniversalBaseModel):
    """
    Adds nested create feature
    """

    id: typing.Optional[int] = None
    feature: int
    live_from: typing.Optional[dt.datetime] = None
    feature_states_to_update: typing.List[typing.Any] = pydantic.Field()
    """
    List of feature states to update as part of this change.
    """

    feature_states_to_create: typing.List[typing.Any] = pydantic.Field()
    """
    List of feature states to create as part of this change.
    """

    segment_ids_to_delete_overrides: typing.List[int] = pydantic.Field()
    """
    List of segment IDs for which the overrides should be deleted as part of this change.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
