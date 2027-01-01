

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .django_attribute_name_enum import DjangoAttributeNameEnum


class PatchedSamlAttributeMapping(UniversalBaseModel):
    id: typing.Optional[int] = None
    saml_configuration: typing.Optional[int] = None
    django_attribute_name: typing.Optional[DjangoAttributeNameEnum] = None
    idp_attribute_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
