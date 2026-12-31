

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.app import App


class GetApiCompareResponse(UniversalBaseModel):
    apps: typing.Optional[typing.List[App]] = None
    matrix: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Severity-coded grid keyed by category.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
