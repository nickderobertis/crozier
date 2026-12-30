

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_contentwarehouse_v1rule import GoogleCloudContentwarehouseV1Rule


class GoogleCloudContentwarehouseV1InvalidRule(UniversalBaseModel):
    """
    A triggered rule that failed the validation check(s) after parsing.
    """

    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    Validation error on a parsed expression.
    """

    rule: typing.Optional[GoogleCloudContentwarehouseV1Rule] = pydantic.Field(default=None)
    """
    Triggered rule.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
