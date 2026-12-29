

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .import_options_group_mode import ImportOptionsGroupMode
from .import_options_update_policy import ImportOptionsUpdatePolicy


class ImportOptions(UniversalBaseModel):
    keep_existing_name: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="keepExistingName"), pydantic.Field(alias="keepExistingName")
    ] = None
    keep_existing_group: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="keepExistingGroup"), pydantic.Field(alias="keepExistingGroup")
    ] = None
    keep_existing_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="keepExistingEnabled"), pydantic.Field(alias="keepExistingEnabled")
    ] = None
    group_mode: typing_extensions.Annotated[
        typing.Optional[ImportOptionsGroupMode], FieldMetadata(alias="groupMode"), pydantic.Field(alias="groupMode")
    ] = None
    group_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="groupName"), pydantic.Field(alias="groupName")
    ] = None
    update_policy: typing_extensions.Annotated[
        typing.Optional[ImportOptionsUpdatePolicy],
        FieldMetadata(alias="updatePolicy"),
        pydantic.Field(alias="updatePolicy"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
