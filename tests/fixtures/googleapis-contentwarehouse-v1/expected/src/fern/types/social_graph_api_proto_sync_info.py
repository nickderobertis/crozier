

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SocialGraphApiProtoSyncInfo(UniversalBaseModel):
    """
    LINT.IfChange
    """

    source_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceId"),
        pydantic.Field(alias="sourceId", description="CP2 sourceid column."),
    ] = None
    """
    CP2 sourceid column.
    """

    sync1: typing.Optional[str] = pydantic.Field(default=None)
    """
    CP2 sync1 column.
    """

    sync2: typing.Optional[str] = pydantic.Field(default=None)
    """
    CP2 sync2 column.
    """

    sync3: typing.Optional[str] = pydantic.Field(default=None)
    """
    CP2 sync3 column.
    """

    sync4: typing.Optional[str] = pydantic.Field(default=None)
    """
    CP2 sync4 column.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
