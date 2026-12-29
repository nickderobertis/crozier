

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .action_info_action import ActionInfoAction


class ActionInfo(UniversalBaseModel):
    """
    The extended properties for a evidence. Includes additional information such as the action for which the evidence was requested/submitted, and whether the evidence is mandatory.
    """

    action: typing.Optional[ActionInfoAction] = pydantic.Field(default=None)
    """
    The action for which the evidence was requested or submitted.
    """

    response_option: typing.Optional[str] = pydantic.Field(default=None)
    """
    The response option for the corresponding action. Possible values:<ul><li><a href="/docs/api/customer-disputes/v1/#definition-acknowledgement_type">Acknowledgement Types</a></li><li><a href="/docs/api/customer-disputes/v1/#definition-response-accept_claim_type">Accept Claim types</a></li></ul>.
    """

    mandatory: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether the evidence is mandatory for the corresponding action and response option.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
