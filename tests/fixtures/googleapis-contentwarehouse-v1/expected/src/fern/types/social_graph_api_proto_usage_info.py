

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SocialGraphApiProtoUsageInfo(UniversalBaseModel):
    """
    Usage information. This is currently used for device contacts. Next ID: 3
    """

    last_time_contacted: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastTimeContacted"),
        pydantic.Field(alias="lastTimeContacted", description="Last time a contact was contacted."),
    ] = None
    """
    Last time a contact was contacted.
    """

    times_contacted: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timesContacted"),
        pydantic.Field(alias="timesContacted", description="Number of times a contact was contacted."),
    ] = None
    """
    Number of times a contact was contacted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
