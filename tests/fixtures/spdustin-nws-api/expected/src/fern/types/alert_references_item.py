

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .alert_id import AlertId


class AlertReferencesItem(UniversalBaseModel):
    id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="@id"),
        pydantic.Field(alias="@id", description="An API link to the prior alert."),
    ] = None
    """
    An API link to the prior alert.
    """

    identifier: typing.Optional[AlertId] = None
    sender: typing.Optional[str] = pydantic.Field(default=None)
    """
    The sender of the prior alert.
    """

    sent: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time the prior alert was sent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
