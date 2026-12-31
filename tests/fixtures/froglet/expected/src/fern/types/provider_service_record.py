

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .execution_mount import ExecutionMount
from .provider_service_record_mode import ProviderServiceRecordMode
from .provider_service_record_publication_state import ProviderServiceRecordPublicationState
from .publication_currency import PublicationCurrency


class ProviderServiceRecord(UniversalBaseModel):
    """
    A service as seen from the provider's public catalog. Price fields are exposed together so clients do not have to infer the settlement rail or discard either fee leg. Provider-private verification fixtures are never included in this record.
    """

    service_id: str
    offer_id: str
    offer_kind: typing.Optional[str] = None
    resource_kind: typing.Optional[str] = None
    project_id: typing.Optional[str] = None
    summary: str
    runtime: typing.Optional[str] = None
    package_kind: typing.Optional[str] = None
    entrypoint_kind: typing.Optional[str] = None
    entrypoint: typing.Optional[str] = None
    contract_version: typing.Optional[str] = None
    mounts: typing.Optional[typing.List[ExecutionMount]] = None
    capabilities: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Provider-required capability strings such as `compute.gpu`; callers must not infer capability support unless listed.
    """

    mode: ProviderServiceRecordMode
    price_sats: int = pydantic.Field()
    """
    Legacy whole-unit total. Read with `price_currency`; the explicit fee legs and `settlement_method` remain authoritative.
    """

    base_fee_msat: int = pydantic.Field()
    """
    Base-fee leg copied from the signed offer price schedule.
    """

    success_fee_msat: int = pydantic.Field()
    """
    Success-fee leg copied from the signed offer price schedule.
    """

    settlement_method: str = pydantic.Field()
    """
    Exact settlement method advertised by the signed offer, such as `none`, `lightning.prepaid.v1`, `lightning.base_fee_plus_success_fee.v1`, or `stripe_mpp.v1`.
    """

    price_currency: typing.Optional[PublicationCurrency] = None
    publication_state: ProviderServiceRecordPublicationState
    provider_id: str
    module_hash: typing.Optional[str] = None
    binding_hash: typing.Optional[str] = None
    starter: typing.Optional[str] = pydantic.Field(default=None)
    """
    Compact JSON example input for LLM/client guidance.
    """

    input_schema: typing.Optional[typing.Dict[str, typing.Any]] = None
    output_schema: typing.Optional[typing.Dict[str, typing.Any]] = None
    module_bytes_hex: typing.Optional[str] = pydantic.Field(default=None)
    """
    Present only in authorized views that request executable binding material.
    """

    inline_source: typing.Optional[str] = pydantic.Field(default=None)
    """
    Present only in authorized views that request executable binding material.
    """

    oci_reference: typing.Optional[str] = pydantic.Field(default=None)
    """
    Present only in authorized views that request executable binding material.
    """

    oci_digest: typing.Optional[str] = pydantic.Field(default=None)
    """
    Present only in authorized views that request executable binding material.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
