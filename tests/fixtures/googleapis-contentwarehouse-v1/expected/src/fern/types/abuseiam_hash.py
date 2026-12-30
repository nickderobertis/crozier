

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AbuseiamHash(UniversalBaseModel):
    """
    Information about various hashes that can be computed on a message ex: simhash, attachment hash, etc
    """

    hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    64 bit hash in the hex form.
    """

    type: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
