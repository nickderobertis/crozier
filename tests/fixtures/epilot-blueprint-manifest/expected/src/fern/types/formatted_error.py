

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .formatted_error_codes import FormattedErrorCodes
from .formatted_error_error import FormattedErrorError


class FormattedError(UniversalBaseModel):
    error: typing.Optional[FormattedErrorError] = None
    code: typing.Optional[FormattedErrorCodes] = None
    data: typing.Optional["FormattedErrorData"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .formatted_error_data import FormattedErrorData

update_forward_refs(FormattedError, FormattedErrorData=FormattedErrorData)
