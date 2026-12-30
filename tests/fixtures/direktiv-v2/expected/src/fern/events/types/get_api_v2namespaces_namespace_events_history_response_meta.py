

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetApiV2NamespacesNamespaceEventsHistoryResponseMeta(UniversalBaseModel):
    previous_page: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="previousPage"), pydantic.Field(alias="previousPage")
    ] = None
    starting_from: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="startingFrom"), pydantic.Field(alias="startingFrom")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
