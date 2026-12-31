

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .feature_collection import FeatureCollection


class FeatureCollectionModification(FeatureCollection):
    inserted: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of inserted feature IDs.
    """

    updated: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of updated features IDs.
    """

    deleted: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of deleted features IDs.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
