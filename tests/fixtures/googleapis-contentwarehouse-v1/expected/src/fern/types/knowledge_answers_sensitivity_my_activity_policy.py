

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_sensitivity_my_activity_policy_my_activity_redacted_action import (
    KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction,
)


class KnowledgeAnswersSensitivityMyActivityPolicy(UniversalBaseModel):
    """
    Policy controlling MyActivity.
    """

    my_activity_redacted_action: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction],
        FieldMetadata(alias="myActivityRedactedAction"),
        pydantic.Field(alias="myActivityRedactedAction"),
    ] = None
    my_activity_redaction_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="myActivityRedactionKey"),
        pydantic.Field(
            alias="myActivityRedactionKey",
            description="This field will be translated by footprints and is used to describe the content that was redacted that will be displayed to the user in MyActivity.",
        ),
    ] = None
    """
    This field will be translated by footprints and is used to describe the content that was redacted that will be displayed to the user in MyActivity.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
