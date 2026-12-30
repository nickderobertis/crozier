

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .spec_apply_request_spec import SpecApplyRequestSpec


class SpecApplyRequest(UniversalBaseModel):
    user: str = pydantic.Field()
    """
    The name of the user making the apply request
    """

    project: str = pydantic.Field()
    """
    The name of the project the request is for
    """

    spec: SpecApplyRequestSpec = pydantic.Field()
    """
    The spec to be applied
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
