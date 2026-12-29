

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NlpSemanticParsingLocalGcidConstraint(UniversalBaseModel):
    gcid: typing.Optional[str] = pydantic.Field(default=None)
    """
    GCID - with the 'gcid:' prefix.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
