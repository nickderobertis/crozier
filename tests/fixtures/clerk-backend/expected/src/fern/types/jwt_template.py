

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .jwt_template_object import JwtTemplateObject


class JwtTemplate(UniversalBaseModel):
    object: JwtTemplateObject
    id: str
    name: str
    claims: typing.Dict[str, typing.Any]
    lifetime: int
    allowed_clock_skew: int
    custom_signing_key: typing.Optional[bool] = None
    signing_algorithm: typing.Optional[str] = None
    created_at: int = pydantic.Field()
    """
    Unix timestamp of creation.
    """

    updated_at: int = pydantic.Field()
    """
    Unix timestamp of last update.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
