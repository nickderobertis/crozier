

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Target(UniversalBaseModel):
    """
    A "target" refers to a type of object which can be observed. Each target has one or more properties.
    """

    description: str
    display: typing.Optional[str] = None
    identifier: typing.Optional[str] = None
    identifier_description: str
    qualifier_descriptions: typing.Optional[typing.List[str]] = None
    kind: typing.Optional[str] = None
    target_id: int
    type: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
