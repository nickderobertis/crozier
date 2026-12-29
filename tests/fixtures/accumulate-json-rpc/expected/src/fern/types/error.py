

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .status_code import StatusCode


class Error(UniversalBaseModel):
    message: typing.Optional[str] = None
    code: typing.Optional[StatusCode] = None
    code_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="codeID"), pydantic.Field(alias="codeID")
    ] = None
    cause: typing.Optional["Error"] = None
    data: typing.Optional[typing.Any] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Error)
