

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .federate_mission_per_connection_settings import FederateMissionPerConnectionSettings


class ApiResponseFederateMissionPerConnectionSettings(UniversalBaseModel):
    version: typing.Optional[str] = None
    type: typing.Optional[str] = None
    data: typing.Optional[FederateMissionPerConnectionSettings] = None
    messages: typing.Optional[typing.List[str]] = None
    node_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nodeId"), pydantic.Field(alias="nodeId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ApiResponseFederateMissionPerConnectionSettings)
