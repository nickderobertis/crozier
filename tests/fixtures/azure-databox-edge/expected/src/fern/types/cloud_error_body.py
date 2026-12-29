

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class CloudErrorBody(UniversalBaseModel):
    """
    An error response from the service.
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    An identifier for the error. Codes are invariant and are intended to be consumed programmatically.
    """

    details: typing.Optional[typing.List["CloudErrorBody"]] = pydantic.Field(default=None)
    """
    A list of additional details about the error.
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    A message describing the error, intended to be suitable for display in a user interface.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(CloudErrorBody)
