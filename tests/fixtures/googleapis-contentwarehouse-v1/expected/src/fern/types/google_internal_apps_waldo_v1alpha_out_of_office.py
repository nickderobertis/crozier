

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleInternalAppsWaldoV1AlphaOutOfOffice(UniversalBaseModel):
    """
    The status indicating the user is out of office.
    """

    come_back_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="comeBackTime"),
        pydantic.Field(
            alias="comeBackTime",
            description="The closest time when the user will be available after this OOO block. This might be different from the end of the OOO block in Calendar, since the OOO block might end on Friday evening, and then the user is outside working hours.",
        ),
    ] = None
    """
    The closest time when the user will be available after this OOO block. This might be different from the end of the OOO block in Calendar, since the OOO block might end on Friday evening, and then the user is outside working hours.
    """

    committed_until: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="committedUntil"),
        pydantic.Field(
            alias="committedUntil",
            description="The time when the user will either stop being committed or change commitment type (i.e. InMeeting, DoNotDisturb, Busy or OutOfOffice < Xh). Note that the goal of this field is to provide information to help users decide how to communicate with a user (see also http://shortn/_wXYXtZScgh). Note that if this OOO block is large (>=Xh), committed_until is not set.",
        ),
    ] = None
    """
    The time when the user will either stop being committed or change commitment type (i.e. InMeeting, DoNotDisturb, Busy or OutOfOffice < Xh). Note that the goal of this field is to provide information to help users decide how to communicate with a user (see also http://shortn/_wXYXtZScgh). Note that if this OOO block is large (>=Xh), committed_until is not set.
    """

    event_summary: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="eventSummary"),
        pydantic.Field(
            alias="eventSummary",
            description='The summary of the corresponding OOO block in Calendar. This is entered by the user, so we return it "as is" - no i18n.',
        ),
    ] = None
    """
    The summary of the corresponding OOO block in Calendar. This is entered by the user, so we return it "as is" - no i18n.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
