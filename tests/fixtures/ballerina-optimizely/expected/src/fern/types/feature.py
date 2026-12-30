

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .feature_environment import FeatureEnvironment
from .feature_variable import FeatureVariable


class Feature(UniversalBaseModel):
    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the Feature has been archived
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Time when the Feature was created
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A short description of this Feature
    """

    environments: typing.Optional[typing.Dict[str, FeatureEnvironment]] = pydantic.Field(default=None)
    """
    The configuration for this Feature's Rollout within each Environment, keyed by Environment key
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID of this Feature
    """

    key: str = pydantic.Field()
    """
    Unique string identifier for this Feature within the Project
    """

    last_modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Date last modified
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the Feature
    """

    project_id: int = pydantic.Field()
    """
    The ID of the Project this Feature belongs to
    """

    variables: typing.Optional[typing.List[FeatureVariable]] = pydantic.Field(default=None)
    """
    Variables define the dynamic configuration of a feature, and each variable can take on a different value on a per-variation basis within a feature test.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
