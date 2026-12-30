

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersSensitivityServingPolicy(UniversalBaseModel):
    """
    Policies controlling RPC Whitelist at serving time.
    """

    enable_rpc_whitelist: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableRpcWhitelist"),
        pydantic.Field(
            alias="enableRpcWhitelist",
            description="If this is set to true, QRewrite will enable RPC Whitelist to be applied in Assistant Server and Genie Rewriter.",
        ),
    ] = None
    """
    If this is set to true, QRewrite will enable RPC Whitelist to be applied in Assistant Server and Genie Rewriter.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
