

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .azure_content_safety_categories import AzureContentSafetyCategories
from .azure_content_safety_settings_output_type import AzureContentSafetySettingsOutputType


class AzureContentSafetySettings(UniversalBaseModel):
    severity_threshold: typing.Optional[int] = pydantic.Field(default=None)
    """
    The minimum severity level to consider content as unsafe, from 1 to 7.
    """

    categories: typing.Optional[AzureContentSafetyCategories] = pydantic.Field(default=None)
    """
    The categories of moderation to check for.
    """

    output_type: typing.Optional[AzureContentSafetySettingsOutputType] = pydantic.Field(default=None)
    """
    The type of severity levels to return on the full 0-7 severity scale, it can be either the trimmed version with four values (0, 2, 4, 6 scores) or the whole range.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
