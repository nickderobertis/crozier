

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ClientOverrides(UniversalBaseModel):
    client: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Client"), pydantic.Field(alias="Client")
    ] = None
    force_recheck: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="ForceRecheck"), pydantic.Field(alias="ForceRecheck")
    ] = None
    qbit_category: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="QbitCategory"), pydantic.Field(alias="QbitCategory")
    ] = None
    qbit_tag: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="QbitTag"), pydantic.Field(alias="QbitTag")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
