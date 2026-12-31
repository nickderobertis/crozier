

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_name_role import ReleaseNameRole


class ReleaseNameComponent(UniversalBaseModel):
    attach_to: typing_extensions.Annotated[
        typing.Optional[typing.List[ReleaseNameRole]], FieldMetadata(alias="AttachTo"), pydantic.Field(alias="AttachTo")
    ] = None
    available_value: typing_extensions.Annotated[
        str, FieldMetadata(alias="AvailableValue"), pydantic.Field(alias="AvailableValue")
    ]
    join: typing_extensions.Annotated[str, FieldMetadata(alias="Join"), pydantic.Field(alias="Join")]
    manual: typing_extensions.Annotated[bool, FieldMetadata(alias="Manual"), pydantic.Field(alias="Manual")]
    present: typing_extensions.Annotated[bool, FieldMetadata(alias="Present"), pydantic.Field(alias="Present")]
    role: typing_extensions.Annotated[ReleaseNameRole, FieldMetadata(alias="Role"), pydantic.Field(alias="Role")]
    value: typing_extensions.Annotated[str, FieldMetadata(alias="Value"), pydantic.Field(alias="Value")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
