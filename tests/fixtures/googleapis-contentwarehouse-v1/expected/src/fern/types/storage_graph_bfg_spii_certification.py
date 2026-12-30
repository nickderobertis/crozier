

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .storage_graph_bfg_authority_feedback_metadata import StorageGraphBfgAuthorityFeedbackMetadata
from .storage_graph_bfg_legal_request_metadata import StorageGraphBfgLegalRequestMetadata
from .storage_graph_bfg_public_information_metadata import StorageGraphBfgPublicInformationMetadata


class StorageGraphBfgSpiiCertification(UniversalBaseModel):
    """
    A fact about potentially sensitive personal info (http://what/SPII) can be "certified" iff it meets specific requirements. See go/kg-spii-certification for details.
    """

    authority_feedback: typing_extensions.Annotated[
        typing.Optional[StorageGraphBfgAuthorityFeedbackMetadata],
        FieldMetadata(alias="authorityFeedback"),
        pydantic.Field(alias="authorityFeedback", description="This fact was provided via KGO / Entity Authority."),
    ] = None
    """
    This fact was provided via KGO / Entity Authority.
    """

    legal_request: typing_extensions.Annotated[
        typing.Optional[StorageGraphBfgLegalRequestMetadata],
        FieldMetadata(alias="legalRequest"),
        pydantic.Field(alias="legalRequest", description="This fact was provided via a legal request."),
    ] = None
    """
    This fact was provided via a legal request.
    """

    public_information: typing_extensions.Annotated[
        typing.Optional[StorageGraphBfgPublicInformationMetadata],
        FieldMetadata(alias="publicInformation"),
        pydantic.Field(
            alias="publicInformation",
            description="This fact is public information. (See go/kg-spii-certification for a description of what qualifies as public information -- simply finding a fact online is not sufficient to certify a fact as public.)",
        ),
    ] = None
    """
    This fact is public information. (See go/kg-spii-certification for a description of what qualifies as public information -- simply finding a fact online is not sufficient to certify a fact as public.)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
