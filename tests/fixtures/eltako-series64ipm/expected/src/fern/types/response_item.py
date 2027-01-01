

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ResponseItem(UniversalBaseModel):
    """
    Generic response item for status and error messages.
    """

    detail: typing.Optional[str] = pydantic.Field(default=None)
    """
    Detail message
    """

    instance: typing.Optional[str] = pydantic.Field(default=None)
    """
    Instance URI
    """

    status: typing.Optional[int] = pydantic.Field(default=None)
    """
    HTTP status code
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Status / Error title
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
