

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .django_attribute_name_enum import DjangoAttributeNameEnum


class SamlAttributeMapping(UniversalBaseModel):
    id: typing.Optional[int] = None
    saml_configuration: int
    django_attribute_name: DjangoAttributeNameEnum
    idp_attribute_name: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
