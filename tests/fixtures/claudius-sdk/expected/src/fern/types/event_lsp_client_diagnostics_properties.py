

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EventLspClientDiagnosticsProperties(UniversalBaseModel):
    server_id: typing_extensions.Annotated[str, FieldMetadata(alias="serverID"), pydantic.Field(alias="serverID")]
    path: str
    diagnostics: typing.List[typing.Any]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
