

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .feature_variable_type import FeatureVariableType


class FeatureVariable(UniversalBaseModel):
    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not this Feature Variable is archived
    """

    default_value: str = pydantic.Field()
    """
    The stringified default value for this Feature Variable. The default value is the value Optimizely SDKs will return when this Feature Variable is accessed by getFeatureVariableValue unless the Feature Variable's value is a part of a feature test variation.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID of this Feature Variable
    """

    key: str = pydantic.Field()
    """
    Unique string identifier for this Feature Variable within the Feature
    """

    type: FeatureVariableType = pydantic.Field()
    """
    The datatype for this Feature Variable
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
