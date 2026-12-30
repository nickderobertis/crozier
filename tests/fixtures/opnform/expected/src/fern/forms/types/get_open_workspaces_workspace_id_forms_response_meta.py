

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetOpenWorkspacesWorkspaceIdFormsResponseMeta(UniversalBaseModel):
    current_page: typing.Optional[float] = None
    from_: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="from"), pydantic.Field(alias="from")
    ] = None
    last_page: typing.Optional[float] = None
    per_page: typing.Optional[float] = None
    to: typing.Optional[float] = None
    total: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
