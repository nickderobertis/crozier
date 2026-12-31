

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SceneButtonDimmerLogicConfigurationSceneValueOverrideExtension(UniversalBaseModel):
    """
    This extension is triggered when the user presses the button for at least 3 sec and maximum of 10 sec./nWhen triggered, the currently setup scene target brightness value attribute is overwritten with the currentBrightness characteristic value of the dimmer
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Boolean attribute to select whether this function is to be activated or not
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
