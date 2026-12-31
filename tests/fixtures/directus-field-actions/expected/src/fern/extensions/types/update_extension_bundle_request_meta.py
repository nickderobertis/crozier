

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UpdateExtensionBundleRequestMeta(UniversalBaseModel):
    """
    Directus metadata for the extension. Where the configuration for the extension in the current project is stored.
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the extension is enabled.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
