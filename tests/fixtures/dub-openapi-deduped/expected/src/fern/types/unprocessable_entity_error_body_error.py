

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .unprocessable_entity_error_body_error_code import UnprocessableEntityErrorBodyErrorCode


class UnprocessableEntityErrorBodyError(UniversalBaseModel):
    code: UnprocessableEntityErrorBodyErrorCode = pydantic.Field()
    """
    A short code indicating the error code returned.
    """

    message: str = pydantic.Field()
    """
    A human readable explanation of what went wrong.
    """

    doc_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    A link to our documentation with more details about this error code
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
