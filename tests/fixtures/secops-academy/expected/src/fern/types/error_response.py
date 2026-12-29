

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .error_response_details_item import ErrorResponseDetailsItem


class ErrorResponse(UniversalBaseModel):
    status: typing.Optional[int] = None
    message: typing.Optional[str] = None
    details: typing.Optional[typing.List[ErrorResponseDetailsItem]] = pydantic.Field(default=None)
    """
    Lista de errores de validación (opcional).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
