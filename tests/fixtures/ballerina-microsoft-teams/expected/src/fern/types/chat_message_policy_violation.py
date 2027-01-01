

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .chat_message_policy_violation_dlp_action import ChatMessagePolicyViolationDlpAction
from .chat_message_policy_violation_user_action import ChatMessagePolicyViolationUserAction
from .chat_message_policy_violation_verdict_details import ChatMessagePolicyViolationVerdictDetails


class ChatMessagePolicyViolation(UniversalBaseModel):
    justification_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="justificationText"),
        pydantic.Field(
            alias="justificationText",
            description="Justification text provided by the sender of the message when overriding a policy violation",
        ),
    ] = None
    """
    Justification text provided by the sender of the message when overriding a policy violation
    """

    user_action: typing_extensions.Annotated[
        typing.Optional[ChatMessagePolicyViolationUserAction],
        FieldMetadata(alias="userAction"),
        pydantic.Field(
            alias="userAction",
            description="Indicates the action taken by the user on a message blocked by the DLP provider. Supported values are: NoneOverrideReportFalsePositiveWhen the DLP provider is updating the message for blocking sensitive content, userAction isn't required",
        ),
    ] = None
    """
    Indicates the action taken by the user on a message blocked by the DLP provider. Supported values are: NoneOverrideReportFalsePositiveWhen the DLP provider is updating the message for blocking sensitive content, userAction isn't required
    """

    policy_tip: typing_extensions.Annotated[
        typing.Optional["ChatMessagePolicyViolationPolicyTip"],
        FieldMetadata(alias="policyTip"),
        pydantic.Field(
            alias="policyTip",
            description="Information to display to the message sender about why the message was flagged as a violation",
        ),
    ] = None
    """
    Information to display to the message sender about why the message was flagged as a violation
    """

    dlp_action: typing_extensions.Annotated[
        typing.Optional[ChatMessagePolicyViolationDlpAction],
        FieldMetadata(alias="dlpAction"),
        pydantic.Field(
            alias="dlpAction",
            description="The action taken by the DLP provider on the message with sensitive content. Supported values are: NoneNotifySender -- Inform the sender of the violation but allow readers to read the message.BlockAccess -- Block readers from reading the message.BlockAccessExternal -- Block users outside the organization from reading the message, while allowing users within the organization to read the message",
        ),
    ] = None
    """
    The action taken by the DLP provider on the message with sensitive content. Supported values are: NoneNotifySender -- Inform the sender of the violation but allow readers to read the message.BlockAccess -- Block readers from reading the message.BlockAccessExternal -- Block users outside the organization from reading the message, while allowing users within the organization to read the message
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    verdict_details: typing_extensions.Annotated[
        typing.Optional[ChatMessagePolicyViolationVerdictDetails],
        FieldMetadata(alias="verdictDetails"),
        pydantic.Field(
            alias="verdictDetails",
            description="Indicates what actions the sender may take in response to the policy violation. Supported values are: NoneAllowFalsePositiveOverride -- Allows the sender to declare the policyViolation to be an error in the DLP app and its rules, and allow readers to see the message again if the dlpAction hides it.AllowOverrideWithoutJustification -- Allows the sender to override the DLP violation and allow readers to see the message again if the dlpAction hides it, without needing to provide an explanation for doing so. AllowOverrideWithJustification -- Allows the sender to override the DLP violation and allow readers to see the message again if the dlpAction hides it, after providing an explanation for doing so.AllowOverrideWithoutJustification and AllowOverrideWithJustification are mutually exclusive",
        ),
    ] = None
    """
    Indicates what actions the sender may take in response to the policy violation. Supported values are: NoneAllowFalsePositiveOverride -- Allows the sender to declare the policyViolation to be an error in the DLP app and its rules, and allow readers to see the message again if the dlpAction hides it.AllowOverrideWithoutJustification -- Allows the sender to override the DLP violation and allow readers to see the message again if the dlpAction hides it, without needing to provide an explanation for doing so. AllowOverrideWithJustification -- Allows the sender to override the DLP violation and allow readers to see the message again if the dlpAction hides it, after providing an explanation for doing so.AllowOverrideWithoutJustification and AllowOverrideWithJustification are mutually exclusive
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .chat_message_policy_violation_policy_tip import ChatMessagePolicyViolationPolicyTip

update_forward_refs(ChatMessagePolicyViolation, ChatMessagePolicyViolationPolicyTip=ChatMessagePolicyViolationPolicyTip)
