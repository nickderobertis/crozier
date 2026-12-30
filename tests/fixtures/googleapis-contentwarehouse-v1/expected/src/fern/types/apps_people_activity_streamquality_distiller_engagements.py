

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleActivityStreamqualityDistillerEngagements(UniversalBaseModel):
    """
    Stores the number of different kind of user engagement actions. Abuse Report is also consider an engagement. Currently we only have abuse report engagements but in future we might add other types of engagements as well.
    """

    report_compromised: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="reportCompromised"),
        pydantic.Field(
            alias="reportCompromised",
            description='Corresponds on "This account might be compromised or hacked" reporting action.',
        ),
    ] = None
    """
    Corresponds on "This account might be compromised or hacked" reporting action.
    """

    report_harassment: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="reportHarassment"),
        pydantic.Field(
            alias="reportHarassment", description='Corresponds on "Harassment or bullying" reporting action.'
        ),
    ] = None
    """
    Corresponds on "Harassment or bullying" reporting action.
    """

    report_hate: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="reportHate"),
        pydantic.Field(
            alias="reportHate", description='Corresponds on "Hate speach or graphic violence" reporting action.'
        ),
    ] = None
    """
    Corresponds on "Hate speach or graphic violence" reporting action.
    """

    report_porn: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="reportPorn"),
        pydantic.Field(
            alias="reportPorn",
            description='Corresponds on "Pornography or sexually explicit material" reporting action.',
        ),
    ] = None
    """
    Corresponds on "Pornography or sexually explicit material" reporting action.
    """

    report_spam: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="reportSpam"),
        pydantic.Field(
            alias="reportSpam", description='Corresponds on "Unwanted commercial content or spam" reporting action.'
        ),
    ] = None
    """
    Corresponds on "Unwanted commercial content or spam" reporting action.
    """

    serve_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serveCount"),
        pydantic.Field(alias="serveCount", description="Number of times this activity was served out of asbe/stanza."),
    ] = None
    """
    Number of times this activity was served out of asbe/stanza.
    """

    time_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timeSec"),
        pydantic.Field(alias="timeSec", description="Timestamp in seconds for which time this record is valid."),
    ] = None
    """
    Timestamp in seconds for which time this record is valid.
    """

    yt_thumbs_down: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ytThumbsDown"),
        pydantic.Field(alias="ytThumbsDown", description="Corresponds on Distiller comment thumbs down action."),
    ] = None
    """
    Corresponds on Distiller comment thumbs down action.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
