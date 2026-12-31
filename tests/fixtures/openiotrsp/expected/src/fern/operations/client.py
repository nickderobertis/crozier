

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.eim_configuration import EimConfiguration
from ..types.enqueue_response import EnqueueResponse
from ..types.initial_eim_association import InitialEimAssociation
from ..types.operation_result_response import OperationResultResponse
from .raw_client import AsyncRawOperationsClient, RawOperationsClient


OMIT = typing.cast(typing.Any, ...)


class OperationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOperationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOperationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOperationsClient
        """
        return self._raw_client

    def trigger_profile_download(
        self,
        *,
        eid: typing.Optional[str] = OMIT,
        eids: typing.Optional[typing.Sequence[str]] = OMIT,
        activation_code: typing.Optional[str] = OMIT,
        smdp_address: typing.Optional[str] = OMIT,
        matching_id: typing.Optional[str] = OMIT,
        default_smdp: typing.Optional[bool] = OMIT,
        smds_address: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EnqueueResponse:
        """
        Queues one profile download trigger per target EID and returns the operation ids immediately.

        Parameters
        ----------
        eid : typing.Optional[str]

        eids : typing.Optional[typing.Sequence[str]]

        activation_code : typing.Optional[str]

        smdp_address : typing.Optional[str]

        matching_id : typing.Optional[str]

        default_smdp : typing.Optional[bool]

        smds_address : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operations queued.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.trigger_profile_download()
        """
        _response = self._raw_client.trigger_profile_download(
            eid=eid,
            eids=eids,
            activation_code=activation_code,
            smdp_address=smdp_address,
            matching_id=matching_id,
            default_smdp=default_smdp,
            smds_address=smds_address,
            request_options=request_options,
        )
        return _response.data

    def enable_profile(
        self,
        eid: str,
        iccid: str,
        *,
        rollback: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EnqueueResponse:
        """
        Builds a signed PSMO enable package and queues it for the target device IPA.

        Parameters
        ----------
        eid : str

        iccid : str

        rollback : typing.Optional[bool]
            Sets the SGP.32 PSMO enable rollback flag for this operation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.enable_profile(
            eid="eid",
            iccid="iccid",
        )
        """
        _response = self._raw_client.enable_profile(eid, iccid, rollback=rollback, request_options=request_options)
        return _response.data

    def disable_profile(
        self, eid: str, iccid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnqueueResponse:
        """
        Builds a signed PSMO disable package and queues it for the target device IPA.

        Parameters
        ----------
        eid : str

        iccid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.disable_profile(
            eid="eid",
            iccid="iccid",
        )
        """
        _response = self._raw_client.disable_profile(eid, iccid, request_options=request_options)
        return _response.data

    def set_fallback_attribute(
        self, eid: str, iccid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnqueueResponse:
        """
        Marks the requested profile as the fallback profile. Fallback execution itself remains an IPA-to-eUICC ES10b operation.

        Parameters
        ----------
        eid : str

        iccid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.set_fallback_attribute(
            eid="eid",
            iccid="iccid",
        )
        """
        _response = self._raw_client.set_fallback_attribute(eid, iccid, request_options=request_options)
        return _response.data

    def unset_fallback_attribute(
        self, eid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnqueueResponse:
        """
        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.unset_fallback_attribute(
            eid="eid",
        )
        """
        _response = self._raw_client.unset_fallback_attribute(eid, request_options=request_options)
        return _response.data

    def delete_profile(
        self, eid: str, iccid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnqueueResponse:
        """
        Builds a signed PSMO delete package and queues it for the target device IPA.

        Parameters
        ----------
        eid : str

        iccid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.delete_profile(
            eid="eid",
            iccid="iccid",
        )
        """
        _response = self._raw_client.delete_profile(eid, iccid, request_options=request_options)
        return _response.data

    def list_profile_info(
        self, eid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnqueueResponse:
        """
        Requests the eUICC profile inventory. A successful result refreshes the eIM persisted profile view.

        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.list_profile_info(
            eid="eid",
        )
        """
        _response = self._raw_client.list_profile_info(eid, request_options=request_options)
        return _response.data

    def get_rat(self, eid: str, *, request_options: typing.Optional[RequestOptions] = None) -> EnqueueResponse:
        """
        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.get_rat(
            eid="eid",
        )
        """
        _response = self._raw_client.get_rat(eid, request_options=request_options)
        return _response.data

    def configure_immediate_enable(
        self,
        eid: str,
        *,
        immediate_enable_flag: typing.Optional[bool] = OMIT,
        default_smdp_oid: typing.Optional[str] = OMIT,
        default_smdp_address: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EnqueueResponse:
        """
        Parameters
        ----------
        eid : str

        immediate_enable_flag : typing.Optional[bool]

        default_smdp_oid : typing.Optional[str]
            Dotted decimal OBJECT IDENTIFIER for the default SM-DP+.

        default_smdp_address : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.configure_immediate_enable(
            eid="eid",
        )
        """
        _response = self._raw_client.configure_immediate_enable(
            eid,
            immediate_enable_flag=immediate_enable_flag,
            default_smdp_oid=default_smdp_oid,
            default_smdp_address=default_smdp_address,
            request_options=request_options,
        )
        return _response.data

    def set_default_dp_address(
        self, eid: str, *, default_dp_address: str, request_options: typing.Optional[RequestOptions] = None
    ) -> EnqueueResponse:
        """
        Parameters
        ----------
        eid : str

        default_dp_address : str
            Default SM-DP+ address as an FQDN.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.set_default_dp_address(
            eid="eid",
            default_dp_address="defaultDpAddress",
        )
        """
        _response = self._raw_client.set_default_dp_address(
            eid, default_dp_address=default_dp_address, request_options=request_options
        )
        return _response.data

    def create_initial_eim_configuration(
        self,
        *,
        eim_id: typing.Optional[str] = OMIT,
        eim_fqdn: typing.Optional[str] = OMIT,
        eim_id_type: typing.Optional[int] = OMIT,
        counter_value: typing.Optional[int] = OMIT,
        association_token: typing.Optional[int] = OMIT,
        eim_public_key_data_base64: typing.Optional[str] = OMIT,
        eim_certificate_base64: typing.Optional[str] = OMIT,
        euicc_ci_pk_id_base64: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EimConfiguration:
        """
        Builds and stores provisioning-ready EimConfigurationData for ES10b AddInitialEim. The eIM does not orchestrate AddInitialEim itself. OpenIoTRSP requires eimFqdn on this path so the provisioned eUICC has a reachable eIM address.

        Parameters
        ----------
        eim_id : typing.Optional[str]
            Defaults to the configured server eIM ID for addEim when omitted.

        eim_fqdn : typing.Optional[str]
            FQDN of the eIM or intermediate server. Required for initial provisioning.

        eim_id_type : typing.Optional[int]

        counter_value : typing.Optional[int]

        association_token : typing.Optional[int]

        eim_public_key_data_base64 : typing.Optional[str]
            X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.

        eim_certificate_base64 : typing.Optional[str]
            X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.

        euicc_ci_pk_id_base64 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EimConfiguration
            Initial eIM configuration data.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.create_initial_eim_configuration()
        """
        _response = self._raw_client.create_initial_eim_configuration(
            eim_id=eim_id,
            eim_fqdn=eim_fqdn,
            eim_id_type=eim_id_type,
            counter_value=counter_value,
            association_token=association_token,
            eim_public_key_data_base64=eim_public_key_data_base64,
            eim_certificate_base64=eim_certificate_base64,
            euicc_ci_pk_id_base64=euicc_ci_pk_id_base64,
            request_options=request_options,
        )
        return _response.data

    def add_eim(
        self,
        eid: str,
        *,
        eim_id: typing.Optional[str] = OMIT,
        eim_fqdn: typing.Optional[str] = OMIT,
        eim_id_type: typing.Optional[int] = OMIT,
        counter_value: typing.Optional[int] = OMIT,
        association_token: typing.Optional[int] = OMIT,
        eim_public_key_data_base64: typing.Optional[str] = OMIT,
        eim_certificate_base64: typing.Optional[str] = OMIT,
        euicc_ci_pk_id_base64: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EnqueueResponse:
        """
        Builds a signed ECO addEim package and queues it for the target device IPA.

        Parameters
        ----------
        eid : str

        eim_id : typing.Optional[str]
            Defaults to the configured server eIM ID for addEim when omitted.

        eim_fqdn : typing.Optional[str]
            FQDN of the eIM or intermediate server. Required for initial provisioning.

        eim_id_type : typing.Optional[int]

        counter_value : typing.Optional[int]

        association_token : typing.Optional[int]

        eim_public_key_data_base64 : typing.Optional[str]
            X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.

        eim_certificate_base64 : typing.Optional[str]
            X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.

        euicc_ci_pk_id_base64 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.add_eim(
            eid="eid",
        )
        """
        _response = self._raw_client.add_eim(
            eid,
            eim_id=eim_id,
            eim_fqdn=eim_fqdn,
            eim_id_type=eim_id_type,
            counter_value=counter_value,
            association_token=association_token,
            eim_public_key_data_base64=eim_public_key_data_base64,
            eim_certificate_base64=eim_certificate_base64,
            euicc_ci_pk_id_base64=euicc_ci_pk_id_base64,
            request_options=request_options,
        )
        return _response.data

    def record_initial_eim_association(
        self,
        eid: str,
        *,
        eim_id: typing.Optional[str] = OMIT,
        eim_fqdn: typing.Optional[str] = OMIT,
        eim_id_type: typing.Optional[int] = OMIT,
        counter_value: typing.Optional[int] = OMIT,
        association_token: typing.Optional[int] = OMIT,
        eim_public_key_data_base64: typing.Optional[str] = OMIT,
        eim_certificate_base64: typing.Optional[str] = OMIT,
        euicc_ci_pk_id_base64: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InitialEimAssociation:
        """
        Stores the Associated eIM state and association token returned by the IPA/eUICC AddInitialEim flow. This endpoint records the result; it does not send ES10b AddInitialEim.

        Parameters
        ----------
        eid : str

        eim_id : typing.Optional[str]
            Defaults to the configured server eIM ID for addEim when omitted.

        eim_fqdn : typing.Optional[str]
            FQDN of the eIM or intermediate server. Required for initial provisioning.

        eim_id_type : typing.Optional[int]

        counter_value : typing.Optional[int]

        association_token : typing.Optional[int]

        eim_public_key_data_base64 : typing.Optional[str]
            X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.

        eim_certificate_base64 : typing.Optional[str]
            X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.

        euicc_ci_pk_id_base64 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InitialEimAssociation
            Initial association recorded.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.record_initial_eim_association(
            eid="eid",
        )
        """
        _response = self._raw_client.record_initial_eim_association(
            eid,
            eim_id=eim_id,
            eim_fqdn=eim_fqdn,
            eim_id_type=eim_id_type,
            counter_value=counter_value,
            association_token=association_token,
            eim_public_key_data_base64=eim_public_key_data_base64,
            eim_certificate_base64=eim_certificate_base64,
            euicc_ci_pk_id_base64=euicc_ci_pk_id_base64,
            request_options=request_options,
        )
        return _response.data

    def update_eim(
        self,
        eid: str,
        eim_id_: str,
        *,
        eim_id: typing.Optional[str] = OMIT,
        eim_fqdn: typing.Optional[str] = OMIT,
        eim_id_type: typing.Optional[int] = OMIT,
        counter_value: typing.Optional[int] = OMIT,
        association_token: typing.Optional[int] = OMIT,
        eim_public_key_data_base64: typing.Optional[str] = OMIT,
        eim_certificate_base64: typing.Optional[str] = OMIT,
        euicc_ci_pk_id_base64: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EnqueueResponse:
        """
        Parameters
        ----------
        eid : str

        eim_id_ : str

        eim_id : typing.Optional[str]
            Defaults to the configured server eIM ID for addEim when omitted.

        eim_fqdn : typing.Optional[str]
            FQDN of the eIM or intermediate server. Required for initial provisioning.

        eim_id_type : typing.Optional[int]

        counter_value : typing.Optional[int]

        association_token : typing.Optional[int]

        eim_public_key_data_base64 : typing.Optional[str]
            X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.

        eim_certificate_base64 : typing.Optional[str]
            X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.

        euicc_ci_pk_id_base64 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.update_eim(
            eid="eid",
            eim_id_="eimId",
        )
        """
        _response = self._raw_client.update_eim(
            eid,
            eim_id_,
            eim_id=eim_id,
            eim_fqdn=eim_fqdn,
            eim_id_type=eim_id_type,
            counter_value=counter_value,
            association_token=association_token,
            eim_public_key_data_base64=eim_public_key_data_base64,
            eim_certificate_base64=eim_certificate_base64,
            euicc_ci_pk_id_base64=euicc_ci_pk_id_base64,
            request_options=request_options,
        )
        return _response.data

    def delete_eim(
        self, eid: str, eim_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnqueueResponse:
        """
        Parameters
        ----------
        eid : str

        eim_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.delete_eim(
            eid="eid",
            eim_id="eimId",
        )
        """
        _response = self._raw_client.delete_eim(eid, eim_id, request_options=request_options)
        return _response.data

    def list_eim(self, eid: str, *, request_options: typing.Optional[RequestOptions] = None) -> EnqueueResponse:
        """
        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.list_eim(
            eid="eid",
        )
        """
        _response = self._raw_client.list_eim(eid, request_options=request_options)
        return _response.data

    def get_operation_result(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OperationResultResponse:
        """
        Returns operation metadata and, once complete, the stored protocol result payload.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OperationResultResponse
            Operation status and optional result.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.operations.get_operation_result(
            id=1000000,
        )
        """
        _response = self._raw_client.get_operation_result(id, request_options=request_options)
        return _response.data


class AsyncOperationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOperationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOperationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOperationsClient
        """
        return self._raw_client

    async def trigger_profile_download(
        self,
        *,
        eid: typing.Optional[str] = OMIT,
        eids: typing.Optional[typing.Sequence[str]] = OMIT,
        activation_code: typing.Optional[str] = OMIT,
        smdp_address: typing.Optional[str] = OMIT,
        matching_id: typing.Optional[str] = OMIT,
        default_smdp: typing.Optional[bool] = OMIT,
        smds_address: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EnqueueResponse:
        """
        Queues one profile download trigger per target EID and returns the operation ids immediately.

        Parameters
        ----------
        eid : typing.Optional[str]

        eids : typing.Optional[typing.Sequence[str]]

        activation_code : typing.Optional[str]

        smdp_address : typing.Optional[str]

        matching_id : typing.Optional[str]

        default_smdp : typing.Optional[bool]

        smds_address : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operations queued.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.trigger_profile_download()


        asyncio.run(main())
        """
        _response = await self._raw_client.trigger_profile_download(
            eid=eid,
            eids=eids,
            activation_code=activation_code,
            smdp_address=smdp_address,
            matching_id=matching_id,
            default_smdp=default_smdp,
            smds_address=smds_address,
            request_options=request_options,
        )
        return _response.data

    async def enable_profile(
        self,
        eid: str,
        iccid: str,
        *,
        rollback: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EnqueueResponse:
        """
        Builds a signed PSMO enable package and queues it for the target device IPA.

        Parameters
        ----------
        eid : str

        iccid : str

        rollback : typing.Optional[bool]
            Sets the SGP.32 PSMO enable rollback flag for this operation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.enable_profile(
                eid="eid",
                iccid="iccid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enable_profile(
            eid, iccid, rollback=rollback, request_options=request_options
        )
        return _response.data

    async def disable_profile(
        self, eid: str, iccid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnqueueResponse:
        """
        Builds a signed PSMO disable package and queues it for the target device IPA.

        Parameters
        ----------
        eid : str

        iccid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.disable_profile(
                eid="eid",
                iccid="iccid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disable_profile(eid, iccid, request_options=request_options)
        return _response.data

    async def set_fallback_attribute(
        self, eid: str, iccid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnqueueResponse:
        """
        Marks the requested profile as the fallback profile. Fallback execution itself remains an IPA-to-eUICC ES10b operation.

        Parameters
        ----------
        eid : str

        iccid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.set_fallback_attribute(
                eid="eid",
                iccid="iccid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_fallback_attribute(eid, iccid, request_options=request_options)
        return _response.data

    async def unset_fallback_attribute(
        self, eid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnqueueResponse:
        """
        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.unset_fallback_attribute(
                eid="eid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unset_fallback_attribute(eid, request_options=request_options)
        return _response.data

    async def delete_profile(
        self, eid: str, iccid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnqueueResponse:
        """
        Builds a signed PSMO delete package and queues it for the target device IPA.

        Parameters
        ----------
        eid : str

        iccid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.delete_profile(
                eid="eid",
                iccid="iccid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_profile(eid, iccid, request_options=request_options)
        return _response.data

    async def list_profile_info(
        self, eid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnqueueResponse:
        """
        Requests the eUICC profile inventory. A successful result refreshes the eIM persisted profile view.

        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.list_profile_info(
                eid="eid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_profile_info(eid, request_options=request_options)
        return _response.data

    async def get_rat(self, eid: str, *, request_options: typing.Optional[RequestOptions] = None) -> EnqueueResponse:
        """
        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.get_rat(
                eid="eid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_rat(eid, request_options=request_options)
        return _response.data

    async def configure_immediate_enable(
        self,
        eid: str,
        *,
        immediate_enable_flag: typing.Optional[bool] = OMIT,
        default_smdp_oid: typing.Optional[str] = OMIT,
        default_smdp_address: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EnqueueResponse:
        """
        Parameters
        ----------
        eid : str

        immediate_enable_flag : typing.Optional[bool]

        default_smdp_oid : typing.Optional[str]
            Dotted decimal OBJECT IDENTIFIER for the default SM-DP+.

        default_smdp_address : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.configure_immediate_enable(
                eid="eid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.configure_immediate_enable(
            eid,
            immediate_enable_flag=immediate_enable_flag,
            default_smdp_oid=default_smdp_oid,
            default_smdp_address=default_smdp_address,
            request_options=request_options,
        )
        return _response.data

    async def set_default_dp_address(
        self, eid: str, *, default_dp_address: str, request_options: typing.Optional[RequestOptions] = None
    ) -> EnqueueResponse:
        """
        Parameters
        ----------
        eid : str

        default_dp_address : str
            Default SM-DP+ address as an FQDN.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.set_default_dp_address(
                eid="eid",
                default_dp_address="defaultDpAddress",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_default_dp_address(
            eid, default_dp_address=default_dp_address, request_options=request_options
        )
        return _response.data

    async def create_initial_eim_configuration(
        self,
        *,
        eim_id: typing.Optional[str] = OMIT,
        eim_fqdn: typing.Optional[str] = OMIT,
        eim_id_type: typing.Optional[int] = OMIT,
        counter_value: typing.Optional[int] = OMIT,
        association_token: typing.Optional[int] = OMIT,
        eim_public_key_data_base64: typing.Optional[str] = OMIT,
        eim_certificate_base64: typing.Optional[str] = OMIT,
        euicc_ci_pk_id_base64: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EimConfiguration:
        """
        Builds and stores provisioning-ready EimConfigurationData for ES10b AddInitialEim. The eIM does not orchestrate AddInitialEim itself. OpenIoTRSP requires eimFqdn on this path so the provisioned eUICC has a reachable eIM address.

        Parameters
        ----------
        eim_id : typing.Optional[str]
            Defaults to the configured server eIM ID for addEim when omitted.

        eim_fqdn : typing.Optional[str]
            FQDN of the eIM or intermediate server. Required for initial provisioning.

        eim_id_type : typing.Optional[int]

        counter_value : typing.Optional[int]

        association_token : typing.Optional[int]

        eim_public_key_data_base64 : typing.Optional[str]
            X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.

        eim_certificate_base64 : typing.Optional[str]
            X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.

        euicc_ci_pk_id_base64 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EimConfiguration
            Initial eIM configuration data.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.create_initial_eim_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_initial_eim_configuration(
            eim_id=eim_id,
            eim_fqdn=eim_fqdn,
            eim_id_type=eim_id_type,
            counter_value=counter_value,
            association_token=association_token,
            eim_public_key_data_base64=eim_public_key_data_base64,
            eim_certificate_base64=eim_certificate_base64,
            euicc_ci_pk_id_base64=euicc_ci_pk_id_base64,
            request_options=request_options,
        )
        return _response.data

    async def add_eim(
        self,
        eid: str,
        *,
        eim_id: typing.Optional[str] = OMIT,
        eim_fqdn: typing.Optional[str] = OMIT,
        eim_id_type: typing.Optional[int] = OMIT,
        counter_value: typing.Optional[int] = OMIT,
        association_token: typing.Optional[int] = OMIT,
        eim_public_key_data_base64: typing.Optional[str] = OMIT,
        eim_certificate_base64: typing.Optional[str] = OMIT,
        euicc_ci_pk_id_base64: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EnqueueResponse:
        """
        Builds a signed ECO addEim package and queues it for the target device IPA.

        Parameters
        ----------
        eid : str

        eim_id : typing.Optional[str]
            Defaults to the configured server eIM ID for addEim when omitted.

        eim_fqdn : typing.Optional[str]
            FQDN of the eIM or intermediate server. Required for initial provisioning.

        eim_id_type : typing.Optional[int]

        counter_value : typing.Optional[int]

        association_token : typing.Optional[int]

        eim_public_key_data_base64 : typing.Optional[str]
            X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.

        eim_certificate_base64 : typing.Optional[str]
            X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.

        euicc_ci_pk_id_base64 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.add_eim(
                eid="eid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_eim(
            eid,
            eim_id=eim_id,
            eim_fqdn=eim_fqdn,
            eim_id_type=eim_id_type,
            counter_value=counter_value,
            association_token=association_token,
            eim_public_key_data_base64=eim_public_key_data_base64,
            eim_certificate_base64=eim_certificate_base64,
            euicc_ci_pk_id_base64=euicc_ci_pk_id_base64,
            request_options=request_options,
        )
        return _response.data

    async def record_initial_eim_association(
        self,
        eid: str,
        *,
        eim_id: typing.Optional[str] = OMIT,
        eim_fqdn: typing.Optional[str] = OMIT,
        eim_id_type: typing.Optional[int] = OMIT,
        counter_value: typing.Optional[int] = OMIT,
        association_token: typing.Optional[int] = OMIT,
        eim_public_key_data_base64: typing.Optional[str] = OMIT,
        eim_certificate_base64: typing.Optional[str] = OMIT,
        euicc_ci_pk_id_base64: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InitialEimAssociation:
        """
        Stores the Associated eIM state and association token returned by the IPA/eUICC AddInitialEim flow. This endpoint records the result; it does not send ES10b AddInitialEim.

        Parameters
        ----------
        eid : str

        eim_id : typing.Optional[str]
            Defaults to the configured server eIM ID for addEim when omitted.

        eim_fqdn : typing.Optional[str]
            FQDN of the eIM or intermediate server. Required for initial provisioning.

        eim_id_type : typing.Optional[int]

        counter_value : typing.Optional[int]

        association_token : typing.Optional[int]

        eim_public_key_data_base64 : typing.Optional[str]
            X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.

        eim_certificate_base64 : typing.Optional[str]
            X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.

        euicc_ci_pk_id_base64 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InitialEimAssociation
            Initial association recorded.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.record_initial_eim_association(
                eid="eid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.record_initial_eim_association(
            eid,
            eim_id=eim_id,
            eim_fqdn=eim_fqdn,
            eim_id_type=eim_id_type,
            counter_value=counter_value,
            association_token=association_token,
            eim_public_key_data_base64=eim_public_key_data_base64,
            eim_certificate_base64=eim_certificate_base64,
            euicc_ci_pk_id_base64=euicc_ci_pk_id_base64,
            request_options=request_options,
        )
        return _response.data

    async def update_eim(
        self,
        eid: str,
        eim_id_: str,
        *,
        eim_id: typing.Optional[str] = OMIT,
        eim_fqdn: typing.Optional[str] = OMIT,
        eim_id_type: typing.Optional[int] = OMIT,
        counter_value: typing.Optional[int] = OMIT,
        association_token: typing.Optional[int] = OMIT,
        eim_public_key_data_base64: typing.Optional[str] = OMIT,
        eim_certificate_base64: typing.Optional[str] = OMIT,
        euicc_ci_pk_id_base64: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EnqueueResponse:
        """
        Parameters
        ----------
        eid : str

        eim_id_ : str

        eim_id : typing.Optional[str]
            Defaults to the configured server eIM ID for addEim when omitted.

        eim_fqdn : typing.Optional[str]
            FQDN of the eIM or intermediate server. Required for initial provisioning.

        eim_id_type : typing.Optional[int]

        counter_value : typing.Optional[int]

        association_token : typing.Optional[int]

        eim_public_key_data_base64 : typing.Optional[str]
            X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.

        eim_certificate_base64 : typing.Optional[str]
            X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.

        euicc_ci_pk_id_base64 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.update_eim(
                eid="eid",
                eim_id_="eimId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_eim(
            eid,
            eim_id_,
            eim_id=eim_id,
            eim_fqdn=eim_fqdn,
            eim_id_type=eim_id_type,
            counter_value=counter_value,
            association_token=association_token,
            eim_public_key_data_base64=eim_public_key_data_base64,
            eim_certificate_base64=eim_certificate_base64,
            euicc_ci_pk_id_base64=euicc_ci_pk_id_base64,
            request_options=request_options,
        )
        return _response.data

    async def delete_eim(
        self, eid: str, eim_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnqueueResponse:
        """
        Parameters
        ----------
        eid : str

        eim_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.delete_eim(
                eid="eid",
                eim_id="eimId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_eim(eid, eim_id, request_options=request_options)
        return _response.data

    async def list_eim(self, eid: str, *, request_options: typing.Optional[RequestOptions] = None) -> EnqueueResponse:
        """
        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnqueueResponse
            Operation queued.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.list_eim(
                eid="eid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_eim(eid, request_options=request_options)
        return _response.data

    async def get_operation_result(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OperationResultResponse:
        """
        Returns operation metadata and, once complete, the stored protocol result payload.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OperationResultResponse
            Operation status and optional result.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.operations.get_operation_result(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_operation_result(id, request_options=request_options)
        return _response.data
