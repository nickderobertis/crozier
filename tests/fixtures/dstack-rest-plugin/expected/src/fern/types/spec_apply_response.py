

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .spec_apply_response_spec import SpecApplyResponseSpec


class SpecApplyResponse(UniversalBaseModel):
    spec: SpecApplyResponseSpec = pydantic.Field()
    """
    The spec to apply, original spec if error otherwise original or mutated by plugin service if approved
    """

    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error message if request is rejected
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
