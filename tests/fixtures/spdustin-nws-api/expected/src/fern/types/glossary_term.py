

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GlossaryTerm(UniversalBaseModel):
    term: typing.Optional[str] = pydantic.Field(default=None)
    """
    The term being defined
    """

    definition: typing.Optional[str] = pydantic.Field(default=None)
    """
    A definition for the term
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
