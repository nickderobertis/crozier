

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ActivityRow(UniversalBaseModel):
    id: int
    kind: str
    at: int
    app_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="appId"), pydantic.Field(alias="appId")
    ] = None
    details: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
