

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetApiV2NamespacesNamespaceRegistriesResponseDataItem(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    a unique string that represent id of the registry
    """

    namespace: typing.Optional[str] = pydantic.Field(default=None)
    """
    the namespace of registry belongs
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    url of the registry
    """

    user: typing.Optional[str] = pydantic.Field(default=None)
    """
    anonymize username of the registry
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
