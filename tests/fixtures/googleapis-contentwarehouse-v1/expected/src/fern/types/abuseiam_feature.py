

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AbuseiamFeature(UniversalBaseModel):
    boolean_value: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="booleanValue"),
        pydantic.Field(alias="booleanValue", description="Exactly one of the following should be filled in."),
    ] = None
    """
    Exactly one of the following should be filled in.
    """

    double_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="doubleValue"), pydantic.Field(alias="doubleValue")
    ] = None
    feature_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="featureCount"),
        pydantic.Field(
            alias="featureCount",
            description="Useful for applications that need to know how many times a specific feature occurs",
        ),
    ] = None
    """
    Useful for applications that need to know how many times a specific feature occurs
    """

    int64value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="int64Value"),
        pydantic.Field(
            alias="int64Value",
            description="Useful for timestamps, or for numerical features where it is helpful for decision scripts to have exact values.",
        ),
    ] = None
    """
    Useful for timestamps, or for numerical features where it is helpful for decision scripts to have exact values.
    """

    integer_value: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="integerValue"),
        pydantic.Field(
            alias="integerValue",
            description="integer value field is deprecated and shall only be used for passing the following features hardcoded in spamiam::SpamIAmMessage: spamiam::OrkutSenderId spamiam::OrkutPostnumReports spamiam::BloggerNumComments spamiam::BloggerNumCommentsByOthers Another hard-coded spamiam feature is spamiam::BlogName, which can be specified via string value.",
        ),
    ] = None
    """
    integer value field is deprecated and shall only be used for passing the following features hardcoded in spamiam::SpamIAmMessage: spamiam::OrkutSenderId spamiam::OrkutPostnumReports spamiam::BloggerNumComments spamiam::BloggerNumCommentsByOthers Another hard-coded spamiam feature is spamiam::BlogName, which can be specified via string value.
    """

    name: typing.Optional[str] = None
    string_value: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="stringValue"), pydantic.Field(alias="stringValue")
    ] = None
    timestamp_sequence: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="timestampSequence"),
        pydantic.Field(
            alias="timestampSequence",
            description="This field should only be used to store a sequence of timestamps associated with the feature.",
        ),
    ] = None
    """
    This field should only be used to store a sequence of timestamps associated with the feature.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
