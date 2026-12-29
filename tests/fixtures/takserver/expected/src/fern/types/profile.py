

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Profile(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    apply_on_enrollment: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="applyOnEnrollment"), pydantic.Field(alias="applyOnEnrollment")
    ] = None
    apply_on_connect: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="applyOnConnect"), pydantic.Field(alias="applyOnConnect")
    ] = None
    type: typing.Optional[str] = None
    updated: typing.Optional[dt.datetime] = None
    tool: typing.Optional[str] = None
    groups: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
