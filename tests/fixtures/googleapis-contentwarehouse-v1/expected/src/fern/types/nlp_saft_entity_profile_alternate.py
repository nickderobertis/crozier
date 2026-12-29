

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NlpSaftEntityProfileAlternate(UniversalBaseModel):
    """
    Alternative names for entity.
    """

    count: typing.Optional[int] = None
    form: typing.Optional[int] = pydantic.Field(default=None)
    """
    see nlp/saft/resolution/name-form.h for values
    """

    frame: typing.Optional[str] = pydantic.Field(default=None)
    """
    frame in SLING encoding
    """

    language: typing.Optional[int] = None
    name: typing.Optional[str] = None
    sources: typing.Optional[int] = pydantic.Field(default=None)
    """
    (1 << SRC_DEFAULT)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
