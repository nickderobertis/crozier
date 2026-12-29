

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .list_component_response import ListComponentResponse


class ListComponentResponseModel(UniversalBaseModel):
    count: typing.Optional[int] = None
    authorized: bool
    results: typing.Optional[typing.List[ListComponentResponse]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
