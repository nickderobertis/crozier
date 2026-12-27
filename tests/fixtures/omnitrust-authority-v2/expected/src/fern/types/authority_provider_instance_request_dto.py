

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .request_attribute import RequestAttribute


class AuthorityProviderInstanceRequestDto(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    Authority instance name
    """

    kind: str = pydantic.Field()
    """
    Kind of Authority instance
    """

    attributes: typing.List[RequestAttribute] = pydantic.Field()
    """
    List of Authority instance Attributes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(AuthorityProviderInstanceRequestDto)
