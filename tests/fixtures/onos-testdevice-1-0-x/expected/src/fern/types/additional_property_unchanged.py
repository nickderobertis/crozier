

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AdditionalPropertyUnchanged(UniversalBaseModel):
    """
    To optionally omit 'required' properties, add them to 'unchanged' list
    """

    unchanged: typing.Optional[str] = pydantic.Field(default=None)
    """
    A comma seperated list of unchanged mandatory attribute names
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
