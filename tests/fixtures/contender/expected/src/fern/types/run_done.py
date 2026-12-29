

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .run_done_type import RunDoneType


class RunDone(UniversalBaseModel):
    detail: typing.Optional[str] = None
    ok: bool
    result_ref: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="resultRef"), pydantic.Field(alias="resultRef")
    ] = None
    type: typing.Optional[RunDoneType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
