

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CommonBlueprintFieldsRequiredFeatures(UniversalBaseModel):
    """
    Feature constraints for blueprint installation
    """

    enabled: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Features that must be enabled in the target org
    """

    disabled: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Features that must be disabled in the target org
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
