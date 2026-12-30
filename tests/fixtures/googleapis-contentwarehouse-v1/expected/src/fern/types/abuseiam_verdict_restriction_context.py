

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .abuseiam_verdict_restriction_context_type import AbuseiamVerdictRestrictionContextType


class AbuseiamVerdictRestrictionContext(UniversalBaseModel):
    """
    Describes a dimension of a context where a verdict applies.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    String identifying the context.
    """

    type: typing.Optional[AbuseiamVerdictRestrictionContextType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
