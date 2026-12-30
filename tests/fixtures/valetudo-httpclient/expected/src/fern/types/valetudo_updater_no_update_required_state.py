

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ValetudoUpdaterNoUpdateRequiredState(UniversalBaseModel):
    class_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="__class"), pydantic.Field(alias="__class")
    ] = None
    meta_data: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]], FieldMetadata(alias="metaData"), pydantic.Field(alias="metaData")
    ] = None
    timestamp: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time this state was entered
    """

    current_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="currentVersion"),
        pydantic.Field(alias="currentVersion", description="The currently running valetudo version"),
    ] = None
    """
    The currently running valetudo version
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
