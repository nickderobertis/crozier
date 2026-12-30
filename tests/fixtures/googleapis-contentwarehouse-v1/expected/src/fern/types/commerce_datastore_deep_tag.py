

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CommerceDatastoreDeepTag(UniversalBaseModel):
    """
    The basic message that contains a single decision output of go/deeptagger.
    """

    confidence: typing.Optional[int] = pydantic.Field(default=None)
    """
    The confidence of the tag, encoded to 14 bits (range [0, 16383]). Due to modeling details, a large number of tags become trustworthy with confidence greater than 0.001, so two bytes of precision are required.
    """

    tag: typing.Optional[int] = pydantic.Field(default=None)
    """
    A Deep Tag enum in uint32 form.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
