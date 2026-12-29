

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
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
from .types.settlement_service_add_imperial_favor_request_amount import SettlementServiceAddImperialFavorRequestAmount
from .types.settlement_service_deduct_imperial_favor_request_amount import (
    SettlementServiceDeductImperialFavorRequestAmount,
)
from .types.settlement_service_transfer_imperial_favor_request_amount import (
    SettlementServiceTransferImperialFavorRequestAmount,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSettlementserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def adminupdatesettlement(
        self, id: str, *, diplomacy: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1AdminUpdateSettlementResponse]:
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
        HttpResponse[SettlementV1AdminUpdateSettlementResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/admin/settlements/{encode_path_param(id)}",
            method="PATCH",
            json={
                "diplomacy": diplomacy,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1AdminUpdateSettlementResponse,
                    parse_obj_as(
                        type_=SettlementV1AdminUpdateSettlementResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def deletesettlement(
        self, settlement_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1DeleteSettlementResponse]:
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
        HttpResponse[SettlementV1DeleteSettlementResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/admin/settlements/{encode_path_param(settlement_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1DeleteSettlementResponse,
                    parse_obj_as(
                        type_=SettlementV1DeleteSettlementResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def listimperialfavorlogs(
        self,
        settlement_id: str,
        *,
        next_token: typing.Optional[str] = None,
        admin_id: typing.Optional[str] = None,
        order_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementV1ListImperialFavorLogsResponse]:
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
        HttpResponse[SettlementV1ListImperialFavorLogsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/admin/settlements/{encode_path_param(settlement_id)}/imperial-favor/logs",
            method="GET",
            params={
                "next_token": next_token,
                "admin_id": admin_id,
                "order_by": order_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1ListImperialFavorLogsResponse,
                    parse_obj_as(
                        type_=SettlementV1ListImperialFavorLogsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def addimperialfavor(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        amount: SettlementServiceAddImperialFavorRequestAmount,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementV1AddImperialFavorResponse]:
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
        HttpResponse[SettlementV1AddImperialFavorResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/admin/settlements/{encode_path_param(settlement_id_path_param)}/imperial-favor:add",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "amount": convert_and_respect_annotation_metadata(
                    object_=amount, annotation=SettlementServiceAddImperialFavorRequestAmount, direction="write"
                ),
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1AddImperialFavorResponse,
                    parse_obj_as(
                        type_=SettlementV1AddImperialFavorResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def deductimperialfavor(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        amount: SettlementServiceDeductImperialFavorRequestAmount,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementV1DeductImperialFavorResponse]:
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
        HttpResponse[SettlementV1DeductImperialFavorResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/admin/settlements/{encode_path_param(settlement_id_path_param)}/imperial-favor:deduct",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "amount": convert_and_respect_annotation_metadata(
                    object_=amount, annotation=SettlementServiceDeductImperialFavorRequestAmount, direction="write"
                ),
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1DeductImperialFavorResponse,
                    parse_obj_as(
                        type_=SettlementV1DeductImperialFavorResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def addowner(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementV1AddOwnerResponse]:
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
        HttpResponse[SettlementV1AddOwnerResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/admin/settlements/{encode_path_param(settlement_id_path_param)}/owners",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "user_id": user_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1AddOwnerResponse,
                    parse_obj_as(
                        type_=SettlementV1AddOwnerResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def removeowner(
        self, settlement_id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1RemoveOwnerResponse]:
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
        HttpResponse[SettlementV1RemoveOwnerResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/admin/settlements/{encode_path_param(settlement_id)}/owners/{encode_path_param(user_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1RemoveOwnerResponse,
                    parse_obj_as(
                        type_=SettlementV1RemoveOwnerResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def setrolesenabled(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementV1SetRolesEnabledResponse]:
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
        HttpResponse[SettlementV1SetRolesEnabledResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/admin/settlements/{encode_path_param(settlement_id_path_param)}/roles:set-enabled",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "enabled": enabled,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1SetRolesEnabledResponse,
                    parse_obj_as(
                        type_=SettlementV1SetRolesEnabledResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1ListResponse]:
        """
        Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SettlementV1ListResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/settlements",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1ListResponse,
                    parse_obj_as(
                        type_=SettlementV1ListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[SettlementV1SubmitResponse]:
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
        HttpResponse[SettlementV1SubmitResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/settlements",
            method="POST",
            json={
                "type": type,
                "name": name,
                "description": description,
                "diplomacy": diplomacy,
                "coordinates": convert_and_respect_annotation_metadata(
                    object_=coordinates, annotation=SettlementV1Vector2, direction="write"
                ),
                "attachments": convert_and_respect_annotation_metadata(
                    object_=attachments,
                    annotation=typing.Sequence[SettlementV1SubmitRequestSubmitAttachment],
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1SubmitResponse,
                    parse_obj_as(
                        type_=SettlementV1SubmitResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def acceptinvitation(
        self, invitation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1AcceptInvitationResponse]:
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
        HttpResponse[SettlementV1AcceptInvitationResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/invitations/{encode_path_param(invitation_id)}:accept",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1AcceptInvitationResponse,
                    parse_obj_as(
                        type_=SettlementV1AcceptInvitationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def rejectinvitation(
        self, invitation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1RejectInvitationResponse]:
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
        HttpResponse[SettlementV1RejectInvitationResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/invitations/{encode_path_param(invitation_id)}:reject",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1RejectInvitationResponse,
                    parse_obj_as(
                        type_=SettlementV1RejectInvitationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def canceljoinrequest(
        self, join_request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1CancelJoinRequestResponse]:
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
        HttpResponse[SettlementV1CancelJoinRequestResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/join-requests/{encode_path_param(join_request_id)}:cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1CancelJoinRequestResponse,
                    parse_obj_as(
                        type_=SettlementV1CancelJoinRequestResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def listpending(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1ListPendingResponse]:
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
        HttpResponse[SettlementV1ListPendingResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/settlements/verifications",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1ListPendingResponse,
                    parse_obj_as(
                        type_=SettlementV1ListPendingResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def transferimperialfavor(
        self,
        from_settlement_id_path_param: str,
        *,
        from_settlement_id: str,
        to_settlement_id: str,
        amount: SettlementServiceTransferImperialFavorRequestAmount,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementV1TransferImperialFavorResponse]:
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
        HttpResponse[SettlementV1TransferImperialFavorResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(from_settlement_id_path_param)}/imperial-favor:transfer",
            method="POST",
            json={
                "from_settlement_id": from_settlement_id,
                "to_settlement_id": to_settlement_id,
                "amount": convert_and_respect_annotation_metadata(
                    object_=amount, annotation=SettlementServiceTransferImperialFavorRequestAmount, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1TransferImperialFavorResponse,
                    parse_obj_as(
                        type_=SettlementV1TransferImperialFavorResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1GetResponse]:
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
        HttpResponse[SettlementV1GetResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1GetResponse,
                    parse_obj_as(
                        type_=SettlementV1GetResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def updatesettlement(
        self,
        id: str,
        *,
        name: str,
        description: str,
        attachments: typing.Sequence[SettlementV1UpdateSettlementRequestUpdateAttachment],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementV1UpdateSettlementResponse]:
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
        HttpResponse[SettlementV1UpdateSettlementResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(id)}",
            method="PATCH",
            json={
                "name": name,
                "description": description,
                "attachments": convert_and_respect_annotation_metadata(
                    object_=attachments,
                    annotation=typing.Sequence[SettlementV1UpdateSettlementRequestUpdateAttachment],
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1UpdateSettlementResponse,
                    parse_obj_as(
                        type_=SettlementV1UpdateSettlementResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def approve(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1ApproveResponse]:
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
        HttpResponse[SettlementV1ApproveResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(id)}/verification:approve",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1ApproveResponse,
                    parse_obj_as(
                        type_=SettlementV1ApproveResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def reject(
        self, id: str, *, rejection_reason: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1RejectResponse]:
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
        HttpResponse[SettlementV1RejectResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(id)}/verification:reject",
            method="POST",
            json={
                "rejection_reason": rejection_reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1RejectResponse,
                    parse_obj_as(
                        type_=SettlementV1RejectResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def updatecontactinfo(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        contact_info: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementV1UpdateContactInfoResponse]:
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
        HttpResponse[SettlementV1UpdateContactInfoResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/contact-info",
            method="PATCH",
            json={
                "settlement_id": settlement_id,
                "contact_info": contact_info,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1UpdateContactInfoResponse,
                    parse_obj_as(
                        type_=SettlementV1UpdateContactInfoResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def getinvitations(
        self, settlement_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1GetInvitationsResponse]:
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
        HttpResponse[SettlementV1GetInvitationsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}/invitations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1GetInvitationsResponse,
                    parse_obj_as(
                        type_=SettlementV1GetInvitationsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def invitemember(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementV1InviteMemberResponse]:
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
        HttpResponse[SettlementV1InviteMemberResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/invitations",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "user_id": user_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1InviteMemberResponse,
                    parse_obj_as(
                        type_=SettlementV1InviteMemberResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def revokeinvitation(
        self,
        settlement_id_path_param: str,
        invitation_id_path_param: str,
        *,
        settlement_id: str,
        invitation_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementV1RevokeInvitationResponse]:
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
        HttpResponse[SettlementV1RevokeInvitationResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/invitations/{encode_path_param(invitation_id_path_param)}:revoke",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "invitation_id": invitation_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1RevokeInvitationResponse,
                    parse_obj_as(
                        type_=SettlementV1RevokeInvitationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def listjoinrequests(
        self, settlement_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1ListJoinRequestsResponse]:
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
        HttpResponse[SettlementV1ListJoinRequestsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}/join-requests",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1ListJoinRequestsResponse,
                    parse_obj_as(
                        type_=SettlementV1ListJoinRequestsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def createjoinrequest(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementV1CreateJoinRequestResponse]:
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
        HttpResponse[SettlementV1CreateJoinRequestResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/join-requests",
            method="POST",
            json={
                "settlement_id": settlement_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1CreateJoinRequestResponse,
                    parse_obj_as(
                        type_=SettlementV1CreateJoinRequestResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def approvejoinrequest(
        self, settlement_id: str, join_request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1ApproveJoinRequestResponse]:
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
        HttpResponse[SettlementV1ApproveJoinRequestResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}/join-requests/{encode_path_param(join_request_id)}:approve",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1ApproveJoinRequestResponse,
                    parse_obj_as(
                        type_=SettlementV1ApproveJoinRequestResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def rejectjoinrequest(
        self, settlement_id: str, join_request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1RejectJoinRequestResponse]:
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
        HttpResponse[SettlementV1RejectJoinRequestResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}/join-requests/{encode_path_param(join_request_id)}:reject",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1RejectJoinRequestResponse,
                    parse_obj_as(
                        type_=SettlementV1RejectJoinRequestResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def removemember(
        self, settlement_id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1RemoveMemberResponse]:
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
        HttpResponse[SettlementV1RemoveMemberResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}/members/{encode_path_param(user_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1RemoveMemberResponse,
                    parse_obj_as(
                        type_=SettlementV1RemoveMemberResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def assignrole(
        self,
        settlement_id_path_param: str,
        user_id_path_param: str,
        *,
        settlement_id: str,
        user_id: str,
        role_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementV1AssignRoleResponse]:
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
        HttpResponse[SettlementV1AssignRoleResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/members/{encode_path_param(user_id_path_param)}/roles",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "user_id": user_id,
                "role_id": role_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1AssignRoleResponse,
                    parse_obj_as(
                        type_=SettlementV1AssignRoleResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def unassignrole(
        self, settlement_id: str, user_id: str, role_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1UnassignRoleResponse]:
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
        HttpResponse[SettlementV1UnassignRoleResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}/members/{encode_path_param(user_id)}/roles/{encode_path_param(role_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1UnassignRoleResponse,
                    parse_obj_as(
                        type_=SettlementV1UnassignRoleResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def transferownership(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        to_user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementV1TransferOwnershipResponse]:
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
        HttpResponse[SettlementV1TransferOwnershipResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/ownership:transfer",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "to_user_id": to_user_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1TransferOwnershipResponse,
                    parse_obj_as(
                        type_=SettlementV1TransferOwnershipResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def createrole(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        name: typing.Optional[str] = OMIT,
        permissions: typing.Optional[typing.Sequence[SettlementV1Permission]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementV1CreateRoleResponse]:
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
        HttpResponse[SettlementV1CreateRoleResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/roles",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "name": name,
                "permissions": permissions,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1CreateRoleResponse,
                    parse_obj_as(
                        type_=SettlementV1CreateRoleResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def deleterole(
        self, settlement_id: str, role_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1DeleteRoleResponse]:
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
        HttpResponse[SettlementV1DeleteRoleResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}/roles/{encode_path_param(role_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1DeleteRoleResponse,
                    parse_obj_as(
                        type_=SettlementV1DeleteRoleResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[SettlementV1UpdateRoleResponse]:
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
        HttpResponse[SettlementV1UpdateRoleResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/roles/{encode_path_param(role_id_path_param)}",
            method="PATCH",
            json={
                "settlement_id": settlement_id,
                "role_id": role_id,
                "name": name,
                "permissions": permissions,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1UpdateRoleResponse,
                    parse_obj_as(
                        type_=SettlementV1UpdateRoleResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def addtagtosettlement(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: typing.Optional[str] = OMIT,
        tag_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementV1AddTagToSettlementResponse]:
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
        HttpResponse[SettlementV1AddTagToSettlementResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/tags",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "tag_id": tag_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1AddTagToSettlementResponse,
                    parse_obj_as(
                        type_=SettlementV1AddTagToSettlementResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def removetagfromsettlement(
        self, settlement_id: str, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1RemoveTagFromSettlementResponse]:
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
        HttpResponse[SettlementV1RemoveTagFromSettlementResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}/tags/{encode_path_param(tag_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1RemoveTagFromSettlementResponse,
                    parse_obj_as(
                        type_=SettlementV1RemoveTagFromSettlementResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def leavesettlement(
        self, settlement_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1LeaveSettlementResponse]:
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
        HttpResponse[SettlementV1LeaveSettlementResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}:leave",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1LeaveSettlementResponse,
                    parse_obj_as(
                        type_=SettlementV1LeaveSettlementResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def getbyuserid(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1GetByUserIdResponse]:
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
        HttpResponse[SettlementV1GetByUserIdResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id)}/settlements",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1GetByUserIdResponse,
                    parse_obj_as(
                        type_=SettlementV1GetByUserIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def getuserinvitations(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1GetUserInvitationsResponse]:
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
        HttpResponse[SettlementV1GetUserInvitationsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id)}/settlements/invitations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1GetUserInvitationsResponse,
                    parse_obj_as(
                        type_=SettlementV1GetUserInvitationsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def getmyjoinrequests(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1GetMyJoinRequestsResponse]:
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
        HttpResponse[SettlementV1GetMyJoinRequestsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id)}/settlements/join-requests",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1GetMyJoinRequestsResponse,
                    parse_obj_as(
                        type_=SettlementV1GetMyJoinRequestsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def verificationstatus(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1VerificationStatusResponse]:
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
        HttpResponse[SettlementV1VerificationStatusResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id)}/settlements/verification:status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1VerificationStatusResponse,
                    parse_obj_as(
                        type_=SettlementV1VerificationStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawSettlementserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def adminupdatesettlement(
        self, id: str, *, diplomacy: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1AdminUpdateSettlementResponse]:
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
        AsyncHttpResponse[SettlementV1AdminUpdateSettlementResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/admin/settlements/{encode_path_param(id)}",
            method="PATCH",
            json={
                "diplomacy": diplomacy,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1AdminUpdateSettlementResponse,
                    parse_obj_as(
                        type_=SettlementV1AdminUpdateSettlementResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def deletesettlement(
        self, settlement_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1DeleteSettlementResponse]:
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
        AsyncHttpResponse[SettlementV1DeleteSettlementResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/admin/settlements/{encode_path_param(settlement_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1DeleteSettlementResponse,
                    parse_obj_as(
                        type_=SettlementV1DeleteSettlementResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def listimperialfavorlogs(
        self,
        settlement_id: str,
        *,
        next_token: typing.Optional[str] = None,
        admin_id: typing.Optional[str] = None,
        order_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementV1ListImperialFavorLogsResponse]:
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
        AsyncHttpResponse[SettlementV1ListImperialFavorLogsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/admin/settlements/{encode_path_param(settlement_id)}/imperial-favor/logs",
            method="GET",
            params={
                "next_token": next_token,
                "admin_id": admin_id,
                "order_by": order_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1ListImperialFavorLogsResponse,
                    parse_obj_as(
                        type_=SettlementV1ListImperialFavorLogsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def addimperialfavor(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        amount: SettlementServiceAddImperialFavorRequestAmount,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementV1AddImperialFavorResponse]:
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
        AsyncHttpResponse[SettlementV1AddImperialFavorResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/admin/settlements/{encode_path_param(settlement_id_path_param)}/imperial-favor:add",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "amount": convert_and_respect_annotation_metadata(
                    object_=amount, annotation=SettlementServiceAddImperialFavorRequestAmount, direction="write"
                ),
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1AddImperialFavorResponse,
                    parse_obj_as(
                        type_=SettlementV1AddImperialFavorResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def deductimperialfavor(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        amount: SettlementServiceDeductImperialFavorRequestAmount,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementV1DeductImperialFavorResponse]:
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
        AsyncHttpResponse[SettlementV1DeductImperialFavorResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/admin/settlements/{encode_path_param(settlement_id_path_param)}/imperial-favor:deduct",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "amount": convert_and_respect_annotation_metadata(
                    object_=amount, annotation=SettlementServiceDeductImperialFavorRequestAmount, direction="write"
                ),
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1DeductImperialFavorResponse,
                    parse_obj_as(
                        type_=SettlementV1DeductImperialFavorResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def addowner(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementV1AddOwnerResponse]:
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
        AsyncHttpResponse[SettlementV1AddOwnerResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/admin/settlements/{encode_path_param(settlement_id_path_param)}/owners",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "user_id": user_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1AddOwnerResponse,
                    parse_obj_as(
                        type_=SettlementV1AddOwnerResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def removeowner(
        self, settlement_id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1RemoveOwnerResponse]:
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
        AsyncHttpResponse[SettlementV1RemoveOwnerResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/admin/settlements/{encode_path_param(settlement_id)}/owners/{encode_path_param(user_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1RemoveOwnerResponse,
                    parse_obj_as(
                        type_=SettlementV1RemoveOwnerResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def setrolesenabled(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementV1SetRolesEnabledResponse]:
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
        AsyncHttpResponse[SettlementV1SetRolesEnabledResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/admin/settlements/{encode_path_param(settlement_id_path_param)}/roles:set-enabled",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "enabled": enabled,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1SetRolesEnabledResponse,
                    parse_obj_as(
                        type_=SettlementV1SetRolesEnabledResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1ListResponse]:
        """
        Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SettlementV1ListResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/settlements",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1ListResponse,
                    parse_obj_as(
                        type_=SettlementV1ListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[SettlementV1SubmitResponse]:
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
        AsyncHttpResponse[SettlementV1SubmitResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/settlements",
            method="POST",
            json={
                "type": type,
                "name": name,
                "description": description,
                "diplomacy": diplomacy,
                "coordinates": convert_and_respect_annotation_metadata(
                    object_=coordinates, annotation=SettlementV1Vector2, direction="write"
                ),
                "attachments": convert_and_respect_annotation_metadata(
                    object_=attachments,
                    annotation=typing.Sequence[SettlementV1SubmitRequestSubmitAttachment],
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1SubmitResponse,
                    parse_obj_as(
                        type_=SettlementV1SubmitResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def acceptinvitation(
        self, invitation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1AcceptInvitationResponse]:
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
        AsyncHttpResponse[SettlementV1AcceptInvitationResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/invitations/{encode_path_param(invitation_id)}:accept",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1AcceptInvitationResponse,
                    parse_obj_as(
                        type_=SettlementV1AcceptInvitationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def rejectinvitation(
        self, invitation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1RejectInvitationResponse]:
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
        AsyncHttpResponse[SettlementV1RejectInvitationResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/invitations/{encode_path_param(invitation_id)}:reject",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1RejectInvitationResponse,
                    parse_obj_as(
                        type_=SettlementV1RejectInvitationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def canceljoinrequest(
        self, join_request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1CancelJoinRequestResponse]:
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
        AsyncHttpResponse[SettlementV1CancelJoinRequestResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/join-requests/{encode_path_param(join_request_id)}:cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1CancelJoinRequestResponse,
                    parse_obj_as(
                        type_=SettlementV1CancelJoinRequestResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def listpending(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1ListPendingResponse]:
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
        AsyncHttpResponse[SettlementV1ListPendingResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/settlements/verifications",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1ListPendingResponse,
                    parse_obj_as(
                        type_=SettlementV1ListPendingResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def transferimperialfavor(
        self,
        from_settlement_id_path_param: str,
        *,
        from_settlement_id: str,
        to_settlement_id: str,
        amount: SettlementServiceTransferImperialFavorRequestAmount,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementV1TransferImperialFavorResponse]:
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
        AsyncHttpResponse[SettlementV1TransferImperialFavorResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(from_settlement_id_path_param)}/imperial-favor:transfer",
            method="POST",
            json={
                "from_settlement_id": from_settlement_id,
                "to_settlement_id": to_settlement_id,
                "amount": convert_and_respect_annotation_metadata(
                    object_=amount, annotation=SettlementServiceTransferImperialFavorRequestAmount, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1TransferImperialFavorResponse,
                    parse_obj_as(
                        type_=SettlementV1TransferImperialFavorResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1GetResponse]:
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
        AsyncHttpResponse[SettlementV1GetResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1GetResponse,
                    parse_obj_as(
                        type_=SettlementV1GetResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def updatesettlement(
        self,
        id: str,
        *,
        name: str,
        description: str,
        attachments: typing.Sequence[SettlementV1UpdateSettlementRequestUpdateAttachment],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementV1UpdateSettlementResponse]:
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
        AsyncHttpResponse[SettlementV1UpdateSettlementResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(id)}",
            method="PATCH",
            json={
                "name": name,
                "description": description,
                "attachments": convert_and_respect_annotation_metadata(
                    object_=attachments,
                    annotation=typing.Sequence[SettlementV1UpdateSettlementRequestUpdateAttachment],
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1UpdateSettlementResponse,
                    parse_obj_as(
                        type_=SettlementV1UpdateSettlementResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def approve(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1ApproveResponse]:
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
        AsyncHttpResponse[SettlementV1ApproveResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(id)}/verification:approve",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1ApproveResponse,
                    parse_obj_as(
                        type_=SettlementV1ApproveResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def reject(
        self, id: str, *, rejection_reason: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1RejectResponse]:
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
        AsyncHttpResponse[SettlementV1RejectResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(id)}/verification:reject",
            method="POST",
            json={
                "rejection_reason": rejection_reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1RejectResponse,
                    parse_obj_as(
                        type_=SettlementV1RejectResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def updatecontactinfo(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        contact_info: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementV1UpdateContactInfoResponse]:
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
        AsyncHttpResponse[SettlementV1UpdateContactInfoResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/contact-info",
            method="PATCH",
            json={
                "settlement_id": settlement_id,
                "contact_info": contact_info,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1UpdateContactInfoResponse,
                    parse_obj_as(
                        type_=SettlementV1UpdateContactInfoResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def getinvitations(
        self, settlement_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1GetInvitationsResponse]:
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
        AsyncHttpResponse[SettlementV1GetInvitationsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}/invitations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1GetInvitationsResponse,
                    parse_obj_as(
                        type_=SettlementV1GetInvitationsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def invitemember(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementV1InviteMemberResponse]:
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
        AsyncHttpResponse[SettlementV1InviteMemberResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/invitations",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "user_id": user_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1InviteMemberResponse,
                    parse_obj_as(
                        type_=SettlementV1InviteMemberResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def revokeinvitation(
        self,
        settlement_id_path_param: str,
        invitation_id_path_param: str,
        *,
        settlement_id: str,
        invitation_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementV1RevokeInvitationResponse]:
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
        AsyncHttpResponse[SettlementV1RevokeInvitationResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/invitations/{encode_path_param(invitation_id_path_param)}:revoke",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "invitation_id": invitation_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1RevokeInvitationResponse,
                    parse_obj_as(
                        type_=SettlementV1RevokeInvitationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def listjoinrequests(
        self, settlement_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1ListJoinRequestsResponse]:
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
        AsyncHttpResponse[SettlementV1ListJoinRequestsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}/join-requests",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1ListJoinRequestsResponse,
                    parse_obj_as(
                        type_=SettlementV1ListJoinRequestsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def createjoinrequest(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementV1CreateJoinRequestResponse]:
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
        AsyncHttpResponse[SettlementV1CreateJoinRequestResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/join-requests",
            method="POST",
            json={
                "settlement_id": settlement_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1CreateJoinRequestResponse,
                    parse_obj_as(
                        type_=SettlementV1CreateJoinRequestResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def approvejoinrequest(
        self, settlement_id: str, join_request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1ApproveJoinRequestResponse]:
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
        AsyncHttpResponse[SettlementV1ApproveJoinRequestResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}/join-requests/{encode_path_param(join_request_id)}:approve",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1ApproveJoinRequestResponse,
                    parse_obj_as(
                        type_=SettlementV1ApproveJoinRequestResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def rejectjoinrequest(
        self, settlement_id: str, join_request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1RejectJoinRequestResponse]:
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
        AsyncHttpResponse[SettlementV1RejectJoinRequestResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}/join-requests/{encode_path_param(join_request_id)}:reject",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1RejectJoinRequestResponse,
                    parse_obj_as(
                        type_=SettlementV1RejectJoinRequestResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def removemember(
        self, settlement_id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1RemoveMemberResponse]:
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
        AsyncHttpResponse[SettlementV1RemoveMemberResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}/members/{encode_path_param(user_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1RemoveMemberResponse,
                    parse_obj_as(
                        type_=SettlementV1RemoveMemberResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def assignrole(
        self,
        settlement_id_path_param: str,
        user_id_path_param: str,
        *,
        settlement_id: str,
        user_id: str,
        role_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementV1AssignRoleResponse]:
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
        AsyncHttpResponse[SettlementV1AssignRoleResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/members/{encode_path_param(user_id_path_param)}/roles",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "user_id": user_id,
                "role_id": role_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1AssignRoleResponse,
                    parse_obj_as(
                        type_=SettlementV1AssignRoleResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def unassignrole(
        self, settlement_id: str, user_id: str, role_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1UnassignRoleResponse]:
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
        AsyncHttpResponse[SettlementV1UnassignRoleResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}/members/{encode_path_param(user_id)}/roles/{encode_path_param(role_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1UnassignRoleResponse,
                    parse_obj_as(
                        type_=SettlementV1UnassignRoleResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def transferownership(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        to_user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementV1TransferOwnershipResponse]:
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
        AsyncHttpResponse[SettlementV1TransferOwnershipResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/ownership:transfer",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "to_user_id": to_user_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1TransferOwnershipResponse,
                    parse_obj_as(
                        type_=SettlementV1TransferOwnershipResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def createrole(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: str,
        name: typing.Optional[str] = OMIT,
        permissions: typing.Optional[typing.Sequence[SettlementV1Permission]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementV1CreateRoleResponse]:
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
        AsyncHttpResponse[SettlementV1CreateRoleResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/roles",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "name": name,
                "permissions": permissions,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1CreateRoleResponse,
                    parse_obj_as(
                        type_=SettlementV1CreateRoleResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def deleterole(
        self, settlement_id: str, role_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1DeleteRoleResponse]:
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
        AsyncHttpResponse[SettlementV1DeleteRoleResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}/roles/{encode_path_param(role_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1DeleteRoleResponse,
                    parse_obj_as(
                        type_=SettlementV1DeleteRoleResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[SettlementV1UpdateRoleResponse]:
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
        AsyncHttpResponse[SettlementV1UpdateRoleResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/roles/{encode_path_param(role_id_path_param)}",
            method="PATCH",
            json={
                "settlement_id": settlement_id,
                "role_id": role_id,
                "name": name,
                "permissions": permissions,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1UpdateRoleResponse,
                    parse_obj_as(
                        type_=SettlementV1UpdateRoleResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def addtagtosettlement(
        self,
        settlement_id_path_param: str,
        *,
        settlement_id: typing.Optional[str] = OMIT,
        tag_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementV1AddTagToSettlementResponse]:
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
        AsyncHttpResponse[SettlementV1AddTagToSettlementResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id_path_param)}/tags",
            method="POST",
            json={
                "settlement_id": settlement_id,
                "tag_id": tag_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1AddTagToSettlementResponse,
                    parse_obj_as(
                        type_=SettlementV1AddTagToSettlementResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def removetagfromsettlement(
        self, settlement_id: str, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1RemoveTagFromSettlementResponse]:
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
        AsyncHttpResponse[SettlementV1RemoveTagFromSettlementResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}/tags/{encode_path_param(tag_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1RemoveTagFromSettlementResponse,
                    parse_obj_as(
                        type_=SettlementV1RemoveTagFromSettlementResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def leavesettlement(
        self, settlement_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1LeaveSettlementResponse]:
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
        AsyncHttpResponse[SettlementV1LeaveSettlementResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/{encode_path_param(settlement_id)}:leave",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1LeaveSettlementResponse,
                    parse_obj_as(
                        type_=SettlementV1LeaveSettlementResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def getbyuserid(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1GetByUserIdResponse]:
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
        AsyncHttpResponse[SettlementV1GetByUserIdResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id)}/settlements",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1GetByUserIdResponse,
                    parse_obj_as(
                        type_=SettlementV1GetByUserIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def getuserinvitations(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1GetUserInvitationsResponse]:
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
        AsyncHttpResponse[SettlementV1GetUserInvitationsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id)}/settlements/invitations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1GetUserInvitationsResponse,
                    parse_obj_as(
                        type_=SettlementV1GetUserInvitationsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def getmyjoinrequests(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1GetMyJoinRequestsResponse]:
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
        AsyncHttpResponse[SettlementV1GetMyJoinRequestsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id)}/settlements/join-requests",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1GetMyJoinRequestsResponse,
                    parse_obj_as(
                        type_=SettlementV1GetMyJoinRequestsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def verificationstatus(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1VerificationStatusResponse]:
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
        AsyncHttpResponse[SettlementV1VerificationStatusResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id)}/settlements/verification:status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1VerificationStatusResponse,
                    parse_obj_as(
                        type_=SettlementV1VerificationStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
