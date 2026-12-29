

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.settlement_v1accept_invitation_response import SettlementV1AcceptInvitationResponse
from ..types.settlement_v1add_imperial_favor_response import SettlementV1AddImperialFavorResponse
from ..types.settlement_v1add_owner_response import SettlementV1AddOwnerResponse
from ..types.settlement_v1add_tag_to_settlement_response import SettlementV1AddTagToSettlementResponse
from ..types.settlement_v1admin_update_settlement_response import SettlementV1AdminUpdateSettlementResponse
from ..types.settlement_v1approve_join_request_response import SettlementV1ApproveJoinRequestResponse
from ..types.settlement_v1approve_response import SettlementV1ApproveResponse
from ..types.settlement_v1assign_role_response import SettlementV1AssignRoleResponse
from ..types.settlement_v1cancel_join_request_response import SettlementV1CancelJoinRequestResponse
from ..types.settlement_v1create_join_request_response import SettlementV1CreateJoinRequestResponse
from ..types.settlement_v1create_role_response import SettlementV1CreateRoleResponse
from ..types.settlement_v1deduct_imperial_favor_response import SettlementV1DeductImperialFavorResponse
from ..types.settlement_v1delete_role_response import SettlementV1DeleteRoleResponse
from ..types.settlement_v1delete_settlement_response import SettlementV1DeleteSettlementResponse
from ..types.settlement_v1get_by_user_id_response import SettlementV1GetByUserIdResponse
from ..types.settlement_v1get_invitations_response import SettlementV1GetInvitationsResponse
from ..types.settlement_v1get_my_join_requests_response import SettlementV1GetMyJoinRequestsResponse
from ..types.settlement_v1get_response import SettlementV1GetResponse
from ..types.settlement_v1get_user_invitations_response import SettlementV1GetUserInvitationsResponse
from ..types.settlement_v1invite_member_response import SettlementV1InviteMemberResponse
from ..types.settlement_v1leave_settlement_response import SettlementV1LeaveSettlementResponse
from ..types.settlement_v1list_imperial_favor_logs_response import SettlementV1ListImperialFavorLogsResponse
from ..types.settlement_v1list_join_requests_response import SettlementV1ListJoinRequestsResponse
from ..types.settlement_v1list_pending_response import SettlementV1ListPendingResponse
from ..types.settlement_v1list_response import SettlementV1ListResponse
from ..types.settlement_v1permission import SettlementV1Permission
from ..types.settlement_v1reject_invitation_response import SettlementV1RejectInvitationResponse
from ..types.settlement_v1reject_join_request_response import SettlementV1RejectJoinRequestResponse
from ..types.settlement_v1reject_response import SettlementV1RejectResponse
from ..types.settlement_v1remove_member_response import SettlementV1RemoveMemberResponse
from ..types.settlement_v1remove_owner_response import SettlementV1RemoveOwnerResponse
from ..types.settlement_v1remove_tag_from_settlement_response import SettlementV1RemoveTagFromSettlementResponse
from ..types.settlement_v1revoke_invitation_response import SettlementV1RevokeInvitationResponse
from ..types.settlement_v1set_roles_enabled_response import SettlementV1SetRolesEnabledResponse
from ..types.settlement_v1submit_request_submit_attachment import SettlementV1SubmitRequestSubmitAttachment
from ..types.settlement_v1submit_request_type import SettlementV1SubmitRequestType
from ..types.settlement_v1submit_response import SettlementV1SubmitResponse
from ..types.settlement_v1transfer_imperial_favor_response import SettlementV1TransferImperialFavorResponse
from ..types.settlement_v1transfer_ownership_response import SettlementV1TransferOwnershipResponse
from ..types.settlement_v1unassign_role_response import SettlementV1UnassignRoleResponse
from ..types.settlement_v1update_contact_info_response import SettlementV1UpdateContactInfoResponse
from ..types.settlement_v1update_role_response import SettlementV1UpdateRoleResponse
from ..types.settlement_v1update_settlement_request_update_attachment import (
    SettlementV1UpdateSettlementRequestUpdateAttachment,
)
from ..types.settlement_v1update_settlement_response import SettlementV1UpdateSettlementResponse
from ..types.settlement_v1vector2 import SettlementV1Vector2
from ..types.settlement_v1verification_status_response import SettlementV1VerificationStatusResponse
from .raw_client import AsyncRawSettlementserviceClient, RawSettlementserviceClient
from .types.settlement_service_add_imperial_favor_request_amount import SettlementServiceAddImperialFavorRequestAmount
from .types.settlement_service_deduct_imperial_favor_request_amount import (
    SettlementServiceDeductImperialFavorRequestAmount,
)
from .types.settlement_service_transfer_imperial_favor_request_amount import (
    SettlementServiceTransferImperialFavorRequestAmount,
)


OMIT = typing.cast(typing.Any, ...)


class SettlementserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSettlementserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSettlementserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSettlementserviceClient
        """
        return self._raw_client

    def adminupdatesettlement(
        self, id: str, *, diplomacy: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1AdminUpdateSettlementResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - PERMISSION_DENIED (403): missing settlements:manage scope
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        diplomacy : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1AdminUpdateSettlementResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.adminupdatesettlement(
            id="id",
            diplomacy="diplomacy",
        )
        """
        _response = self._raw_client.adminupdatesettlement(id, diplomacy=diplomacy, request_options=request_options)
        return _response.data

    def deletesettlement(
        self, settlement_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1DeleteSettlementResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - PERMISSION_DENIED (403): missing settlements:manage scope
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1DeleteSettlementResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.deletesettlement(
            settlement_id="settlement_id",
        )
        """
        _response = self._raw_client.deletesettlement(settlement_id, request_options=request_options)
        return _response.data

    def listimperialfavorlogs(
        self,
        settlement_id: str,
        *,
        next_token: typing.Optional[str] = None,
        admin_id: typing.Optional[str] = None,
        order_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1ListImperialFavorLogsResponse:
        """
        Errors:
           - PERMISSION_DENIED (403): missing settlements:manage scope
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        next_token : typing.Optional[str]
            (OPTIONAL)

        admin_id : typing.Optional[str]
            (OPTIONAL) Filter logs by the admin who performed the operation.

        order_by : typing.Optional[str]
            (OPTIONAL) Sort order. Format: "field [asc|desc]". Default: "created_at desc".
             Allowed fields: created_at, settlement_id, admin_id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1ListImperialFavorLogsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.listimperialfavorlogs(
            settlement_id="settlement_id",
        )
        """
        _response = self._raw_client.listimperialfavorlogs(
            settlement_id, next_token=next_token, admin_id=admin_id, order_by=order_by, request_options=request_options
        )
        return _response.data

    def addimperialfavor(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        amount: SettlementServiceAddImperialFavorRequestAmount,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1AddImperialFavorResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - INVALID_ARGUMENT (400): amount must be positive
           - PERMISSION_DENIED (403): missing settlements:manage scope
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        amount : SettlementServiceAddImperialFavorRequestAmount

        reason : typing.Optional[str]
            (OPTIONAL)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1AddImperialFavorResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.addimperialfavor(
            settlement_id_path_param="settlement_id",
            settlement_id="settlement_id",
            amount=1,
        )
        """
        _response = self._raw_client.addimperialfavor(
            settlement_id_path_param,
            settlement_id=settlement_id,
            amount=amount,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    def deductimperialfavor(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        amount: SettlementServiceDeductImperialFavorRequestAmount,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1DeductImperialFavorResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - INVALID_ARGUMENT (400): amount must be positive; insufficient favor balance
           - PERMISSION_DENIED (403): missing settlements:manage scope
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        amount : SettlementServiceDeductImperialFavorRequestAmount

        reason : typing.Optional[str]
            (OPTIONAL)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1DeductImperialFavorResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.deductimperialfavor(
            settlement_id_path_param="settlement_id",
            settlement_id="settlement_id",
            amount=1,
        )
        """
        _response = self._raw_client.deductimperialfavor(
            settlement_id_path_param,
            settlement_id=settlement_id,
            amount=amount,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    def addowner(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1AddOwnerResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement or member not found
           - PERMISSION_DENIED (403): missing settlements:manage scope
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1AddOwnerResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.addowner(
            settlement_id_path_param="settlement_id",
            settlement_id="settlement_id",
            user_id="user_id",
        )
        """
        _response = self._raw_client.addowner(
            settlement_id_path_param, settlement_id=settlement_id, user_id=user_id, request_options=request_options
        )
        return _response.data

    def removeowner(
        self, settlement_id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1RemoveOwnerResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement or member not found
           - FAILED_PRECONDITION (400): cannot revoke the last owner
           - PERMISSION_DENIED (403): missing settlements:manage scope
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1RemoveOwnerResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.removeowner(
            settlement_id="settlement_id",
            user_id="user_id",
        )
        """
        _response = self._raw_client.removeowner(settlement_id, user_id, request_options=request_options)
        return _response.data

    def setrolesenabled(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1SetRolesEnabledResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - PERMISSION_DENIED (403): missing settlements:manage scope
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1SetRolesEnabledResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.setrolesenabled(
            settlement_id_path_param="settlement_id",
            settlement_id="settlement_id",
        )
        """
        _response = self._raw_client.setrolesenabled(
            settlement_id_path_param, settlement_id=settlement_id, enabled=enabled, request_options=request_options
        )
        return _response.data

    def list(self, *, request_options: typing.Optional[RequestOptions] = None) -> SettlementV1ListResponse:
        """
        Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1ListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.list()
        """
        _response = self._raw_client.list(request_options=request_options)
        return _response.data

    def submit(
        self,
        *,
        type: SettlementV1SubmitRequestType,
        name: str,
        description: str,
        diplomacy: str,
        coordinates: SettlementV1Vector2,
        attachments: typing.Sequence[SettlementV1SubmitRequestSubmitAttachment],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1SubmitResponse:
        """
        On first call creates a new request; on subsequent calls upgrades an approved settlement.

         Errors:
           - INVALID_ARGUMENT (400): attachments is empty; invalid settlement type
           - ALREADY_EXISTS (409): settlement request is already pending
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): storage upload or database failure

        Parameters
        ----------
        type : SettlementV1SubmitRequestType

        name : str

        description : str

        diplomacy : str

        coordinates : SettlementV1Vector2

        attachments : typing.Sequence[SettlementV1SubmitRequestSubmitAttachment]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1SubmitResponse
            Success

        Examples
        --------
        from fern import (
            FernApi,
            SettlementV1SubmitRequestSubmitAttachment,
            SettlementV1SubmitRequestType,
            SettlementV1Vector2,
        )

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.submit(
            type=SettlementV1SubmitRequestType.TYPE_UNSPECIFIED,
            name="name",
            description="description",
            diplomacy="diplomacy",
            coordinates=SettlementV1Vector2(),
            attachments=[
                SettlementV1SubmitRequestSubmitAttachment(
                    url="url",
                    description="description",
                )
            ],
        )
        """
        _response = self._raw_client.submit(
            type=type,
            name=name,
            description=description,
            diplomacy=diplomacy,
            coordinates=coordinates,
            attachments=attachments,
            request_options=request_options,
        )
        return _response.data

    def acceptinvitation(
        self, invitation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1AcceptInvitationResponse:
        """
        Errors:
           - NOT_FOUND (404): invitation not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        invitation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1AcceptInvitationResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.acceptinvitation(
            invitation_id="invitation_id",
        )
        """
        _response = self._raw_client.acceptinvitation(invitation_id, request_options=request_options)
        return _response.data

    def rejectinvitation(
        self, invitation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1RejectInvitationResponse:
        """
        Errors:
           - NOT_FOUND (404): invitation not found for authenticated user
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        invitation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1RejectInvitationResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.rejectinvitation(
            invitation_id="invitation_id",
        )
        """
        _response = self._raw_client.rejectinvitation(invitation_id, request_options=request_options)
        return _response.data

    def canceljoinrequest(
        self, join_request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1CancelJoinRequestResponse:
        """
        Errors:
           - NOT_FOUND (404): join request not found for the caller
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        join_request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1CancelJoinRequestResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.canceljoinrequest(
            join_request_id="join_request_id",
        )
        """
        _response = self._raw_client.canceljoinrequest(join_request_id, request_options=request_options)
        return _response.data

    def listpending(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1ListPendingResponse:
        """
        Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1ListPendingResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.listpending()
        """
        _response = self._raw_client.listpending(request_options=request_options)
        return _response.data

    def transferimperialfavor(
        self,
        from_settlement_id_path_param: str,
        *,
        from_settlement_id: str,
        to_settlement_id: str,
        amount: SettlementServiceTransferImperialFavorRequestAmount,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1TransferImperialFavorResponse:
        """
        Errors:
           - INVALID_ARGUMENT (400): amount <= 0 or missing fields
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): caller is not the leader of from_settlement_id
           - FAILED_PRECONDITION (412): insufficient imperial favor balance
           - INTERNAL (500): database failure

        Parameters
        ----------
        from_settlement_id_path_param : str

        from_settlement_id : str

        to_settlement_id : str

        amount : SettlementServiceTransferImperialFavorRequestAmount

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1TransferImperialFavorResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.transferimperialfavor(
            from_settlement_id_path_param="from_settlement_id",
            from_settlement_id="from_settlement_id",
            to_settlement_id="to_settlement_id",
            amount=1,
        )
        """
        _response = self._raw_client.transferimperialfavor(
            from_settlement_id_path_param,
            from_settlement_id=from_settlement_id,
            to_settlement_id=to_settlement_id,
            amount=amount,
            request_options=request_options,
        )
        return _response.data

    def get(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> SettlementV1GetResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1GetResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.get(
            id="id",
        )
        """
        _response = self._raw_client.get(id, request_options=request_options)
        return _response.data

    def updatesettlement(
        self,
        id: str,
        *,
        name: str,
        description: str,
        attachments: typing.Sequence[SettlementV1UpdateSettlementRequestUpdateAttachment],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1UpdateSettlementResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - PERMISSION_DENIED (403): caller is not the settlement leader
           - INVALID_ARGUMENT (400): attachments is empty; invalid attachment url
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        name : str

        description : str

        attachments : typing.Sequence[SettlementV1UpdateSettlementRequestUpdateAttachment]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1UpdateSettlementResponse
            Success

        Examples
        --------
        from fern import FernApi, SettlementV1UpdateSettlementRequestUpdateAttachment

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.updatesettlement(
            id="id",
            name="name",
            description="description",
            attachments=[
                SettlementV1UpdateSettlementRequestUpdateAttachment(
                    url="url",
                    description="description",
                )
            ],
        )
        """
        _response = self._raw_client.updatesettlement(
            id, name=name, description=description, attachments=attachments, request_options=request_options
        )
        return _response.data

    def approve(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1ApproveResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement request not found
           - FAILED_PRECONDITION (400): settlement request already approved
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1ApproveResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.approve(
            id="id",
        )
        """
        _response = self._raw_client.approve(id, request_options=request_options)
        return _response.data

    def reject(
        self, id: str, *, rejection_reason: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1RejectResponse:
        """
        Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        rejection_reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1RejectResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.reject(
            id="id",
            rejection_reason="rejection_reason",
        )
        """
        _response = self._raw_client.reject(id, rejection_reason=rejection_reason, request_options=request_options)
        return _response.data

    def updatecontactinfo(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        contact_info: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1UpdateContactInfoResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - INVALID_ARGUMENT (400): contact info too long or contains forbidden characters
           - PERMISSION_DENIED (403): caller is not an owner
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        contact_info : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1UpdateContactInfoResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.updatecontactinfo(
            settlement_id_path_param="settlement_id",
            settlement_id="settlement_id",
        )
        """
        _response = self._raw_client.updatecontactinfo(
            settlement_id_path_param,
            settlement_id=settlement_id,
            contact_info=contact_info,
            request_options=request_options,
        )
        return _response.data

    def getinvitations(
        self, settlement_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1GetInvitationsResponse:
        """
        Errors:
           - PERMISSION_DENIED (403): caller is not the settlement leader
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1GetInvitationsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.getinvitations(
            settlement_id="settlement_id",
        )
        """
        _response = self._raw_client.getinvitations(settlement_id, request_options=request_options)
        return _response.data

    def invitemember(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1InviteMemberResponse:
        """
        Errors:
           - PERMISSION_DENIED (403): caller is not the settlement leader
           - ALREADY_EXISTS (409): user is already a member of the settlement
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1InviteMemberResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.invitemember(
            settlement_id_path_param="settlement_id",
            settlement_id="settlement_id",
            user_id="user_id",
        )
        """
        _response = self._raw_client.invitemember(
            settlement_id_path_param, settlement_id=settlement_id, user_id=user_id, request_options=request_options
        )
        return _response.data

    def revokeinvitation(
        self,
        settlement_id_path_param: str,
        invitation_id_path_param: str,
        *,
        settlement_id: str,
        invitation_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1RevokeInvitationResponse:
        """
        Errors:
           - PERMISSION_DENIED (403): caller is not the settlement leader
           - NOT_FOUND (404): invitation not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        invitation_id_path_param : str

        settlement_id : str

        invitation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1RevokeInvitationResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.revokeinvitation(
            settlement_id_path_param="settlement_id",
            invitation_id_path_param="invitation_id",
            settlement_id="settlement_id",
            invitation_id="invitation_id",
        )
        """
        _response = self._raw_client.revokeinvitation(
            settlement_id_path_param,
            invitation_id_path_param,
            settlement_id=settlement_id,
            invitation_id=invitation_id,
            request_options=request_options,
        )
        return _response.data

    def listjoinrequests(
        self, settlement_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1ListJoinRequestsResponse:
        """
        Errors:
           - PERMISSION_DENIED (403): caller lacks the review_join_request permission
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1ListJoinRequestsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.listjoinrequests(
            settlement_id="settlement_id",
        )
        """
        _response = self._raw_client.listjoinrequests(settlement_id, request_options=request_options)
        return _response.data

    def createjoinrequest(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1CreateJoinRequestResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - ALREADY_EXISTS (409): caller already belongs to a settlement or already applied here
           - RESOURCE_EXHAUSTED (429): caller has reached the active join-request limit
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1CreateJoinRequestResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.createjoinrequest(
            settlement_id_path_param="settlement_id",
            settlement_id="settlement_id",
        )
        """
        _response = self._raw_client.createjoinrequest(
            settlement_id_path_param, settlement_id=settlement_id, request_options=request_options
        )
        return _response.data

    def approvejoinrequest(
        self, settlement_id: str, join_request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1ApproveJoinRequestResponse:
        """
        Errors:
           - NOT_FOUND (404): join request not found
           - ALREADY_EXISTS (409): applicant already joined another settlement
           - PERMISSION_DENIED (403): caller lacks the review_join_request permission
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        join_request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1ApproveJoinRequestResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.approvejoinrequest(
            settlement_id="settlement_id",
            join_request_id="join_request_id",
        )
        """
        _response = self._raw_client.approvejoinrequest(settlement_id, join_request_id, request_options=request_options)
        return _response.data

    def rejectjoinrequest(
        self, settlement_id: str, join_request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1RejectJoinRequestResponse:
        """
        Errors:
           - NOT_FOUND (404): join request not found
           - PERMISSION_DENIED (403): caller lacks the review_join_request permission
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        join_request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1RejectJoinRequestResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.rejectjoinrequest(
            settlement_id="settlement_id",
            join_request_id="join_request_id",
        )
        """
        _response = self._raw_client.rejectjoinrequest(settlement_id, join_request_id, request_options=request_options)
        return _response.data

    def removemember(
        self, settlement_id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1RemoveMemberResponse:
        """
        Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): caller is neither the settlement leader nor a moderator
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1RemoveMemberResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.removemember(
            settlement_id="settlement_id",
            user_id="user_id",
        )
        """
        _response = self._raw_client.removemember(settlement_id, user_id, request_options=request_options)
        return _response.data

    def assignrole(
        self,
        settlement_id_path_param: str,
        user_id_path_param: str,
        *,
        settlement_id: str,
        user_id: str,
        role_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1AssignRoleResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement, role, or member not found
           - FAILED_PRECONDITION (400): roles disabled; cannot assign the owner role
           - PERMISSION_DENIED (403): caller is not an owner
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        user_id_path_param : str

        settlement_id : str

        user_id : str

        role_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1AssignRoleResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.assignrole(
            settlement_id_path_param="settlement_id",
            user_id_path_param="user_id",
            settlement_id="settlement_id",
            user_id="user_id",
            role_id="role_id",
        )
        """
        _response = self._raw_client.assignrole(
            settlement_id_path_param,
            user_id_path_param,
            settlement_id=settlement_id,
            user_id=user_id,
            role_id=role_id,
            request_options=request_options,
        )
        return _response.data

    def unassignrole(
        self, settlement_id: str, user_id: str, role_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1UnassignRoleResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement or member not found
           - PERMISSION_DENIED (403): caller is not an owner
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        user_id : str

        role_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1UnassignRoleResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.unassignrole(
            settlement_id="settlement_id",
            user_id="user_id",
            role_id="role_id",
        )
        """
        _response = self._raw_client.unassignrole(settlement_id, user_id, role_id, request_options=request_options)
        return _response.data

    def transferownership(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        to_user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1TransferOwnershipResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement or target member not found
           - PERMISSION_DENIED (403): caller is not an owner
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        to_user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1TransferOwnershipResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.transferownership(
            settlement_id_path_param="settlement_id",
            settlement_id="settlement_id",
            to_user_id="to_user_id",
        )
        """
        _response = self._raw_client.transferownership(
            settlement_id_path_param,
            settlement_id=settlement_id,
            to_user_id=to_user_id,
            request_options=request_options,
        )
        return _response.data

    def createrole(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        name: typing.Optional[str] = OMIT,
        permissions: typing.Optional[typing.Sequence[SettlementV1Permission]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1CreateRoleResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - FAILED_PRECONDITION (400): roles disabled; role limit reached
           - PERMISSION_DENIED (403): caller is not an owner
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        name : typing.Optional[str]

        permissions : typing.Optional[typing.Sequence[SettlementV1Permission]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1CreateRoleResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.createrole(
            settlement_id_path_param="settlement_id",
            settlement_id="settlement_id",
        )
        """
        _response = self._raw_client.createrole(
            settlement_id_path_param,
            settlement_id=settlement_id,
            name=name,
            permissions=permissions,
            request_options=request_options,
        )
        return _response.data

    def deleterole(
        self, settlement_id: str, role_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1DeleteRoleResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement or role not found
           - PERMISSION_DENIED (403): caller is not an owner
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        role_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1DeleteRoleResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.deleterole(
            settlement_id="settlement_id",
            role_id="role_id",
        )
        """
        _response = self._raw_client.deleterole(settlement_id, role_id, request_options=request_options)
        return _response.data

    def updaterole(
        self,
        settlement_id_path_param: str,
        role_id_path_param: str,
        *,
        settlement_id: str,
        role_id: str,
        name: typing.Optional[str] = OMIT,
        permissions: typing.Optional[typing.Sequence[SettlementV1Permission]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1UpdateRoleResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement or role not found
           - FAILED_PRECONDITION (400): roles disabled
           - PERMISSION_DENIED (403): caller is not an owner
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        role_id_path_param : str

        settlement_id : str

        role_id : str

        name : typing.Optional[str]

        permissions : typing.Optional[typing.Sequence[SettlementV1Permission]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1UpdateRoleResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.updaterole(
            settlement_id_path_param="settlement_id",
            role_id_path_param="role_id",
            settlement_id="settlement_id",
            role_id="role_id",
        )
        """
        _response = self._raw_client.updaterole(
            settlement_id_path_param,
            role_id_path_param,
            settlement_id=settlement_id,
            role_id=role_id,
            name=name,
            permissions=permissions,
            request_options=request_options,
        )
        return _response.data

    def addtagtosettlement(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: typing.Optional[str] = OMIT,
        tag_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1AddTagToSettlementResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement or tag not found
           - ALREADY_EXISTS (409): settlement already has this tag
           - FAILED_PRECONDITION (400): tag is not active; too many tags limit reached
           - PERMISSION_DENIED (403): requires tags:manage privilege
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : typing.Optional[str]

        tag_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1AddTagToSettlementResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.addtagtosettlement(
            settlement_id_path_param="settlement_id",
        )
        """
        _response = self._raw_client.addtagtosettlement(
            settlement_id_path_param, settlement_id=settlement_id, tag_id=tag_id, request_options=request_options
        )
        return _response.data

    def removetagfromsettlement(
        self, settlement_id: str, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1RemoveTagFromSettlementResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement or tag not found
           - PERMISSION_DENIED (403): requires tags:manage privilege
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        tag_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1RemoveTagFromSettlementResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.removetagfromsettlement(
            settlement_id="settlement_id",
            tag_id="tag_id",
        )
        """
        _response = self._raw_client.removetagfromsettlement(settlement_id, tag_id, request_options=request_options)
        return _response.data

    def leavesettlement(
        self, settlement_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1LeaveSettlementResponse:
        """
        Errors:
           - NOT_FOUND (404): caller does not belong to a settlement
           - FAILED_PRECONDITION (400): caller is the last owner
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1LeaveSettlementResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.leavesettlement(
            settlement_id="settlement_id",
        )
        """
        _response = self._raw_client.leavesettlement(settlement_id, request_options=request_options)
        return _response.data

    def getbyuserid(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1GetByUserIdResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found for user
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1GetByUserIdResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.getbyuserid(
            user_id="user_id",
        )
        """
        _response = self._raw_client.getbyuserid(user_id, request_options=request_options)
        return _response.data

    def getuserinvitations(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1GetUserInvitationsResponse:
        """
        Errors:
           - PERMISSION_DENIED (403): user_id in request does not match authenticated user
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1GetUserInvitationsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.getuserinvitations(
            user_id="user_id",
        )
        """
        _response = self._raw_client.getuserinvitations(user_id, request_options=request_options)
        return _response.data

    def getmyjoinrequests(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1GetMyJoinRequestsResponse:
        """
        Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1GetMyJoinRequestsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.getmyjoinrequests(
            user_id="user_id",
        )
        """
        _response = self._raw_client.getmyjoinrequests(user_id, request_options=request_options)
        return _response.data

    def verificationstatus(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1VerificationStatusResponse:
        """
        Errors:
           - NOT_FOUND (404): no settlement request found for user
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1VerificationStatusResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementservice.verificationstatus(
            user_id="user_id",
        )
        """
        _response = self._raw_client.verificationstatus(user_id, request_options=request_options)
        return _response.data


class AsyncSettlementserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSettlementserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSettlementserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSettlementserviceClient
        """
        return self._raw_client

    async def adminupdatesettlement(
        self, id: str, *, diplomacy: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1AdminUpdateSettlementResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - PERMISSION_DENIED (403): missing settlements:manage scope
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        diplomacy : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1AdminUpdateSettlementResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.adminupdatesettlement(
                id="id",
                diplomacy="diplomacy",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.adminupdatesettlement(
            id, diplomacy=diplomacy, request_options=request_options
        )
        return _response.data

    async def deletesettlement(
        self, settlement_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1DeleteSettlementResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - PERMISSION_DENIED (403): missing settlements:manage scope
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1DeleteSettlementResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.deletesettlement(
                settlement_id="settlement_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deletesettlement(settlement_id, request_options=request_options)
        return _response.data

    async def listimperialfavorlogs(
        self,
        settlement_id: str,
        *,
        next_token: typing.Optional[str] = None,
        admin_id: typing.Optional[str] = None,
        order_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1ListImperialFavorLogsResponse:
        """
        Errors:
           - PERMISSION_DENIED (403): missing settlements:manage scope
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        next_token : typing.Optional[str]
            (OPTIONAL)

        admin_id : typing.Optional[str]
            (OPTIONAL) Filter logs by the admin who performed the operation.

        order_by : typing.Optional[str]
            (OPTIONAL) Sort order. Format: "field [asc|desc]". Default: "created_at desc".
             Allowed fields: created_at, settlement_id, admin_id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1ListImperialFavorLogsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.listimperialfavorlogs(
                settlement_id="settlement_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.listimperialfavorlogs(
            settlement_id, next_token=next_token, admin_id=admin_id, order_by=order_by, request_options=request_options
        )
        return _response.data

    async def addimperialfavor(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        amount: SettlementServiceAddImperialFavorRequestAmount,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1AddImperialFavorResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - INVALID_ARGUMENT (400): amount must be positive
           - PERMISSION_DENIED (403): missing settlements:manage scope
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        amount : SettlementServiceAddImperialFavorRequestAmount

        reason : typing.Optional[str]
            (OPTIONAL)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1AddImperialFavorResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.addimperialfavor(
                settlement_id_path_param="settlement_id",
                settlement_id="settlement_id",
                amount=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.addimperialfavor(
            settlement_id_path_param,
            settlement_id=settlement_id,
            amount=amount,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    async def deductimperialfavor(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        amount: SettlementServiceDeductImperialFavorRequestAmount,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1DeductImperialFavorResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - INVALID_ARGUMENT (400): amount must be positive; insufficient favor balance
           - PERMISSION_DENIED (403): missing settlements:manage scope
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        amount : SettlementServiceDeductImperialFavorRequestAmount

        reason : typing.Optional[str]
            (OPTIONAL)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1DeductImperialFavorResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.deductimperialfavor(
                settlement_id_path_param="settlement_id",
                settlement_id="settlement_id",
                amount=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deductimperialfavor(
            settlement_id_path_param,
            settlement_id=settlement_id,
            amount=amount,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    async def addowner(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1AddOwnerResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement or member not found
           - PERMISSION_DENIED (403): missing settlements:manage scope
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1AddOwnerResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.addowner(
                settlement_id_path_param="settlement_id",
                settlement_id="settlement_id",
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.addowner(
            settlement_id_path_param, settlement_id=settlement_id, user_id=user_id, request_options=request_options
        )
        return _response.data

    async def removeowner(
        self, settlement_id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1RemoveOwnerResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement or member not found
           - FAILED_PRECONDITION (400): cannot revoke the last owner
           - PERMISSION_DENIED (403): missing settlements:manage scope
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1RemoveOwnerResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.removeowner(
                settlement_id="settlement_id",
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.removeowner(settlement_id, user_id, request_options=request_options)
        return _response.data

    async def setrolesenabled(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1SetRolesEnabledResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - PERMISSION_DENIED (403): missing settlements:manage scope
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1SetRolesEnabledResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.setrolesenabled(
                settlement_id_path_param="settlement_id",
                settlement_id="settlement_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.setrolesenabled(
            settlement_id_path_param, settlement_id=settlement_id, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def list(self, *, request_options: typing.Optional[RequestOptions] = None) -> SettlementV1ListResponse:
        """
        Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1ListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.list()


        asyncio.run(main())
        """
        _response = await self._raw_client.list(request_options=request_options)
        return _response.data

    async def submit(
        self,
        *,
        type: SettlementV1SubmitRequestType,
        name: str,
        description: str,
        diplomacy: str,
        coordinates: SettlementV1Vector2,
        attachments: typing.Sequence[SettlementV1SubmitRequestSubmitAttachment],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1SubmitResponse:
        """
        On first call creates a new request; on subsequent calls upgrades an approved settlement.

         Errors:
           - INVALID_ARGUMENT (400): attachments is empty; invalid settlement type
           - ALREADY_EXISTS (409): settlement request is already pending
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): storage upload or database failure

        Parameters
        ----------
        type : SettlementV1SubmitRequestType

        name : str

        description : str

        diplomacy : str

        coordinates : SettlementV1Vector2

        attachments : typing.Sequence[SettlementV1SubmitRequestSubmitAttachment]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1SubmitResponse
            Success

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            SettlementV1SubmitRequestSubmitAttachment,
            SettlementV1SubmitRequestType,
            SettlementV1Vector2,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.submit(
                type=SettlementV1SubmitRequestType.TYPE_UNSPECIFIED,
                name="name",
                description="description",
                diplomacy="diplomacy",
                coordinates=SettlementV1Vector2(),
                attachments=[
                    SettlementV1SubmitRequestSubmitAttachment(
                        url="url",
                        description="description",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit(
            type=type,
            name=name,
            description=description,
            diplomacy=diplomacy,
            coordinates=coordinates,
            attachments=attachments,
            request_options=request_options,
        )
        return _response.data

    async def acceptinvitation(
        self, invitation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1AcceptInvitationResponse:
        """
        Errors:
           - NOT_FOUND (404): invitation not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        invitation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1AcceptInvitationResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.acceptinvitation(
                invitation_id="invitation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.acceptinvitation(invitation_id, request_options=request_options)
        return _response.data

    async def rejectinvitation(
        self, invitation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1RejectInvitationResponse:
        """
        Errors:
           - NOT_FOUND (404): invitation not found for authenticated user
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        invitation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1RejectInvitationResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.rejectinvitation(
                invitation_id="invitation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rejectinvitation(invitation_id, request_options=request_options)
        return _response.data

    async def canceljoinrequest(
        self, join_request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1CancelJoinRequestResponse:
        """
        Errors:
           - NOT_FOUND (404): join request not found for the caller
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        join_request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1CancelJoinRequestResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.canceljoinrequest(
                join_request_id="join_request_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.canceljoinrequest(join_request_id, request_options=request_options)
        return _response.data

    async def listpending(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1ListPendingResponse:
        """
        Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1ListPendingResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.listpending()


        asyncio.run(main())
        """
        _response = await self._raw_client.listpending(request_options=request_options)
        return _response.data

    async def transferimperialfavor(
        self,
        from_settlement_id_path_param: str,
        *,
        from_settlement_id: str,
        to_settlement_id: str,
        amount: SettlementServiceTransferImperialFavorRequestAmount,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1TransferImperialFavorResponse:
        """
        Errors:
           - INVALID_ARGUMENT (400): amount <= 0 or missing fields
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): caller is not the leader of from_settlement_id
           - FAILED_PRECONDITION (412): insufficient imperial favor balance
           - INTERNAL (500): database failure

        Parameters
        ----------
        from_settlement_id_path_param : str

        from_settlement_id : str

        to_settlement_id : str

        amount : SettlementServiceTransferImperialFavorRequestAmount

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1TransferImperialFavorResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.transferimperialfavor(
                from_settlement_id_path_param="from_settlement_id",
                from_settlement_id="from_settlement_id",
                to_settlement_id="to_settlement_id",
                amount=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.transferimperialfavor(
            from_settlement_id_path_param,
            from_settlement_id=from_settlement_id,
            to_settlement_id=to_settlement_id,
            amount=amount,
            request_options=request_options,
        )
        return _response.data

    async def get(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> SettlementV1GetResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1GetResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.get(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(id, request_options=request_options)
        return _response.data

    async def updatesettlement(
        self,
        id: str,
        *,
        name: str,
        description: str,
        attachments: typing.Sequence[SettlementV1UpdateSettlementRequestUpdateAttachment],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1UpdateSettlementResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - PERMISSION_DENIED (403): caller is not the settlement leader
           - INVALID_ARGUMENT (400): attachments is empty; invalid attachment url
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        name : str

        description : str

        attachments : typing.Sequence[SettlementV1UpdateSettlementRequestUpdateAttachment]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1UpdateSettlementResponse
            Success

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            SettlementV1UpdateSettlementRequestUpdateAttachment,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.updatesettlement(
                id="id",
                name="name",
                description="description",
                attachments=[
                    SettlementV1UpdateSettlementRequestUpdateAttachment(
                        url="url",
                        description="description",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.updatesettlement(
            id, name=name, description=description, attachments=attachments, request_options=request_options
        )
        return _response.data

    async def approve(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1ApproveResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement request not found
           - FAILED_PRECONDITION (400): settlement request already approved
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1ApproveResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.approve(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.approve(id, request_options=request_options)
        return _response.data

    async def reject(
        self, id: str, *, rejection_reason: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1RejectResponse:
        """
        Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        rejection_reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1RejectResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.reject(
                id="id",
                rejection_reason="rejection_reason",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reject(
            id, rejection_reason=rejection_reason, request_options=request_options
        )
        return _response.data

    async def updatecontactinfo(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        contact_info: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1UpdateContactInfoResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - INVALID_ARGUMENT (400): contact info too long or contains forbidden characters
           - PERMISSION_DENIED (403): caller is not an owner
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        contact_info : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1UpdateContactInfoResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.updatecontactinfo(
                settlement_id_path_param="settlement_id",
                settlement_id="settlement_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.updatecontactinfo(
            settlement_id_path_param,
            settlement_id=settlement_id,
            contact_info=contact_info,
            request_options=request_options,
        )
        return _response.data

    async def getinvitations(
        self, settlement_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1GetInvitationsResponse:
        """
        Errors:
           - PERMISSION_DENIED (403): caller is not the settlement leader
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1GetInvitationsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.getinvitations(
                settlement_id="settlement_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getinvitations(settlement_id, request_options=request_options)
        return _response.data

    async def invitemember(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1InviteMemberResponse:
        """
        Errors:
           - PERMISSION_DENIED (403): caller is not the settlement leader
           - ALREADY_EXISTS (409): user is already a member of the settlement
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1InviteMemberResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.invitemember(
                settlement_id_path_param="settlement_id",
                settlement_id="settlement_id",
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.invitemember(
            settlement_id_path_param, settlement_id=settlement_id, user_id=user_id, request_options=request_options
        )
        return _response.data

    async def revokeinvitation(
        self,
        settlement_id_path_param: str,
        invitation_id_path_param: str,
        *,
        settlement_id: str,
        invitation_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1RevokeInvitationResponse:
        """
        Errors:
           - PERMISSION_DENIED (403): caller is not the settlement leader
           - NOT_FOUND (404): invitation not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        invitation_id_path_param : str

        settlement_id : str

        invitation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1RevokeInvitationResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.revokeinvitation(
                settlement_id_path_param="settlement_id",
                invitation_id_path_param="invitation_id",
                settlement_id="settlement_id",
                invitation_id="invitation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revokeinvitation(
            settlement_id_path_param,
            invitation_id_path_param,
            settlement_id=settlement_id,
            invitation_id=invitation_id,
            request_options=request_options,
        )
        return _response.data

    async def listjoinrequests(
        self, settlement_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1ListJoinRequestsResponse:
        """
        Errors:
           - PERMISSION_DENIED (403): caller lacks the review_join_request permission
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1ListJoinRequestsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.listjoinrequests(
                settlement_id="settlement_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.listjoinrequests(settlement_id, request_options=request_options)
        return _response.data

    async def createjoinrequest(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1CreateJoinRequestResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - ALREADY_EXISTS (409): caller already belongs to a settlement or already applied here
           - RESOURCE_EXHAUSTED (429): caller has reached the active join-request limit
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1CreateJoinRequestResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.createjoinrequest(
                settlement_id_path_param="settlement_id",
                settlement_id="settlement_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.createjoinrequest(
            settlement_id_path_param, settlement_id=settlement_id, request_options=request_options
        )
        return _response.data

    async def approvejoinrequest(
        self, settlement_id: str, join_request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1ApproveJoinRequestResponse:
        """
        Errors:
           - NOT_FOUND (404): join request not found
           - ALREADY_EXISTS (409): applicant already joined another settlement
           - PERMISSION_DENIED (403): caller lacks the review_join_request permission
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        join_request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1ApproveJoinRequestResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.approvejoinrequest(
                settlement_id="settlement_id",
                join_request_id="join_request_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.approvejoinrequest(
            settlement_id, join_request_id, request_options=request_options
        )
        return _response.data

    async def rejectjoinrequest(
        self, settlement_id: str, join_request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1RejectJoinRequestResponse:
        """
        Errors:
           - NOT_FOUND (404): join request not found
           - PERMISSION_DENIED (403): caller lacks the review_join_request permission
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        join_request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1RejectJoinRequestResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.rejectjoinrequest(
                settlement_id="settlement_id",
                join_request_id="join_request_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rejectjoinrequest(
            settlement_id, join_request_id, request_options=request_options
        )
        return _response.data

    async def removemember(
        self, settlement_id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1RemoveMemberResponse:
        """
        Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): caller is neither the settlement leader nor a moderator
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1RemoveMemberResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.removemember(
                settlement_id="settlement_id",
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.removemember(settlement_id, user_id, request_options=request_options)
        return _response.data

    async def assignrole(
        self,
        settlement_id_path_param: str,
        user_id_path_param: str,
        *,
        settlement_id: str,
        user_id: str,
        role_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1AssignRoleResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement, role, or member not found
           - FAILED_PRECONDITION (400): roles disabled; cannot assign the owner role
           - PERMISSION_DENIED (403): caller is not an owner
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        user_id_path_param : str

        settlement_id : str

        user_id : str

        role_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1AssignRoleResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.assignrole(
                settlement_id_path_param="settlement_id",
                user_id_path_param="user_id",
                settlement_id="settlement_id",
                user_id="user_id",
                role_id="role_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.assignrole(
            settlement_id_path_param,
            user_id_path_param,
            settlement_id=settlement_id,
            user_id=user_id,
            role_id=role_id,
            request_options=request_options,
        )
        return _response.data

    async def unassignrole(
        self, settlement_id: str, user_id: str, role_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1UnassignRoleResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement or member not found
           - PERMISSION_DENIED (403): caller is not an owner
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        user_id : str

        role_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1UnassignRoleResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.unassignrole(
                settlement_id="settlement_id",
                user_id="user_id",
                role_id="role_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unassignrole(
            settlement_id, user_id, role_id, request_options=request_options
        )
        return _response.data

    async def transferownership(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        to_user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1TransferOwnershipResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement or target member not found
           - PERMISSION_DENIED (403): caller is not an owner
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        to_user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1TransferOwnershipResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.transferownership(
                settlement_id_path_param="settlement_id",
                settlement_id="settlement_id",
                to_user_id="to_user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.transferownership(
            settlement_id_path_param,
            settlement_id=settlement_id,
            to_user_id=to_user_id,
            request_options=request_options,
        )
        return _response.data

    async def createrole(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        name: typing.Optional[str] = OMIT,
        permissions: typing.Optional[typing.Sequence[SettlementV1Permission]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1CreateRoleResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found
           - FAILED_PRECONDITION (400): roles disabled; role limit reached
           - PERMISSION_DENIED (403): caller is not an owner
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : str

        name : typing.Optional[str]

        permissions : typing.Optional[typing.Sequence[SettlementV1Permission]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1CreateRoleResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.createrole(
                settlement_id_path_param="settlement_id",
                settlement_id="settlement_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.createrole(
            settlement_id_path_param,
            settlement_id=settlement_id,
            name=name,
            permissions=permissions,
            request_options=request_options,
        )
        return _response.data

    async def deleterole(
        self, settlement_id: str, role_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1DeleteRoleResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement or role not found
           - PERMISSION_DENIED (403): caller is not an owner
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        role_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1DeleteRoleResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.deleterole(
                settlement_id="settlement_id",
                role_id="role_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deleterole(settlement_id, role_id, request_options=request_options)
        return _response.data

    async def updaterole(
        self,
        settlement_id_path_param: str,
        role_id_path_param: str,
        *,
        settlement_id: str,
        role_id: str,
        name: typing.Optional[str] = OMIT,
        permissions: typing.Optional[typing.Sequence[SettlementV1Permission]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1UpdateRoleResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement or role not found
           - FAILED_PRECONDITION (400): roles disabled
           - PERMISSION_DENIED (403): caller is not an owner
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        role_id_path_param : str

        settlement_id : str

        role_id : str

        name : typing.Optional[str]

        permissions : typing.Optional[typing.Sequence[SettlementV1Permission]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1UpdateRoleResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.updaterole(
                settlement_id_path_param="settlement_id",
                role_id_path_param="role_id",
                settlement_id="settlement_id",
                role_id="role_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.updaterole(
            settlement_id_path_param,
            role_id_path_param,
            settlement_id=settlement_id,
            role_id=role_id,
            name=name,
            permissions=permissions,
            request_options=request_options,
        )
        return _response.data

    async def addtagtosettlement(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: typing.Optional[str] = OMIT,
        tag_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1AddTagToSettlementResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement or tag not found
           - ALREADY_EXISTS (409): settlement already has this tag
           - FAILED_PRECONDITION (400): tag is not active; too many tags limit reached
           - PERMISSION_DENIED (403): requires tags:manage privilege
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id_path_param : str

        settlement_id : typing.Optional[str]

        tag_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1AddTagToSettlementResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.addtagtosettlement(
                settlement_id_path_param="settlement_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.addtagtosettlement(
            settlement_id_path_param, settlement_id=settlement_id, tag_id=tag_id, request_options=request_options
        )
        return _response.data

    async def removetagfromsettlement(
        self, settlement_id: str, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1RemoveTagFromSettlementResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement or tag not found
           - PERMISSION_DENIED (403): requires tags:manage privilege
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        tag_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1RemoveTagFromSettlementResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.removetagfromsettlement(
                settlement_id="settlement_id",
                tag_id="tag_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.removetagfromsettlement(
            settlement_id, tag_id, request_options=request_options
        )
        return _response.data

    async def leavesettlement(
        self, settlement_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1LeaveSettlementResponse:
        """
        Errors:
           - NOT_FOUND (404): caller does not belong to a settlement
           - FAILED_PRECONDITION (400): caller is the last owner
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        settlement_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1LeaveSettlementResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.leavesettlement(
                settlement_id="settlement_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.leavesettlement(settlement_id, request_options=request_options)
        return _response.data

    async def getbyuserid(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1GetByUserIdResponse:
        """
        Errors:
           - NOT_FOUND (404): settlement not found for user
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1GetByUserIdResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.getbyuserid(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getbyuserid(user_id, request_options=request_options)
        return _response.data

    async def getuserinvitations(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1GetUserInvitationsResponse:
        """
        Errors:
           - PERMISSION_DENIED (403): user_id in request does not match authenticated user
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1GetUserInvitationsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.getuserinvitations(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getuserinvitations(user_id, request_options=request_options)
        return _response.data

    async def getmyjoinrequests(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1GetMyJoinRequestsResponse:
        """
        Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1GetMyJoinRequestsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.getmyjoinrequests(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getmyjoinrequests(user_id, request_options=request_options)
        return _response.data

    async def verificationstatus(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1VerificationStatusResponse:
        """
        Errors:
           - NOT_FOUND (404): no settlement request found for user
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1VerificationStatusResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementservice.verificationstatus(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.verificationstatus(user_id, request_options=request_options)
        return _response.data
