

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Fields(UniversalBaseModel):
    """
    The include and exclude members specify an array of
    property names that are either included or excluded
    from the result, respectively. If both include and
    exclude are specified, include takes precedence.
    Values should include the full JSON path of the property.
    """

    include: typing.Optional[typing.List[str]] = None
    exclude: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
