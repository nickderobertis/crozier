

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .execution_mount import ExecutionMount
from .provider_control_offer_record_offer import ProviderControlOfferRecordOffer
from .provider_control_offer_record_publication_state import ProviderControlOfferRecordPublicationState


class ProviderControlOfferRecord(UniversalBaseModel):
    """
    Provider-control view of a published offer plus local binding metadata.
    """

    publication_state: typing.Optional[ProviderControlOfferRecordPublicationState] = None
    service_id: typing.Optional[str] = None
    project_id: typing.Optional[str] = None
    source_kind: typing.Optional[str] = None
    runtime: typing.Optional[str] = None
    package_kind: typing.Optional[str] = None
    entrypoint_kind: typing.Optional[str] = None
    entrypoint: typing.Optional[str] = None
    contract_version: typing.Optional[str] = None
    mounts: typing.Optional[typing.List[ExecutionMount]] = None
    capabilities: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Provider-required capability strings such as `compute.gpu`.
    """

    mode: typing.Optional[str] = None
    summary: typing.Optional[str] = None
    module_hash: typing.Optional[str] = None
    binding_hash: typing.Optional[str] = None
    starter: typing.Optional[str] = pydantic.Field(default=None)
    """
    Compact JSON example input for LLM/client guidance; not stronger than `input_schema`.
    """

    input_schema: typing.Optional[typing.Dict[str, typing.Any]] = None
    output_schema: typing.Optional[typing.Dict[str, typing.Any]] = None
    offer: typing.Optional[ProviderControlOfferRecordOffer] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
