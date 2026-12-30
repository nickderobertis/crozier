

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.contact import Contact
from ..types.contact_history import ContactHistory
from ..types.contact_list import ContactList
from ..types.contact_list_page import ContactListPage
from ..types.contact_page import ContactPage
from ..types.do_not_contact import DoNotContact
from ..types.do_not_contact_page import DoNotContactPage
from ..types.item_list_universal_do_not_contact import ItemListUniversalDoNotContact
from ..types.resource_id import ResourceId
from ..types.resource_id_list import ResourceIdList
from .raw_client import AsyncRawContactsClient, RawContactsClient


OMIT = typing.cast(typing.Any, ...)


class ContactsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawContactsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawContactsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawContactsClient
        """
        return self._raw_client

    def find_contacts(
        self,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        id: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        number: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        contact_list_id: typing.Optional[int] = None,
        property_name: typing.Optional[str] = None,
        property_value: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContactPage:
        """
        Find user's contacts by id, contact list, or on any property name. Returns a paged list of contacts

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        id : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            A list of contact IDs. If the id parameter is included, the other query parameters are ignored.

        number : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multiple contact numbers can be specified. If the number parameter is included, the other query parameters are ignored.

        contact_list_id : typing.Optional[int]
            Filters contacts by a particular contact list

        property_name : typing.Optional[str]
            Name of a contact property to search by

        property_value : typing.Optional[str]
            Value of a contact property to search by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContactPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.find_contacts()
        """
        _response = self._raw_client.find_contacts(
            fields=fields,
            limit=limit,
            offset=offset,
            id=id,
            number=number,
            contact_list_id=contact_list_id,
            property_name=property_name,
            property_value=property_value,
            request_options=request_options,
        )
        return _response.data

    def create_contacts(
        self, *, request: typing.Sequence[Contact], request_options: typing.Optional[RequestOptions] = None
    ) -> ResourceIdList:
        """
        Creates contacts in CallFire system. Only values from the next list can be used as external system parameter in contact creation: **NATION_BUILDER, SALES_FORCE_CONTACTS, SALES_FORCE_LEADS, SALES_FORCE_REPORTS, ZOHO, MAIL_CHIMP**. See [contacts validation rules](https://www.callfire.com/help/docs/getting-started/managing-contacts/validating-contacts#section1)

        Parameters
        ----------
        request : typing.Sequence[Contact]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceIdList
            successful operation

        Examples
        --------
        from fern import Contact, FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.create_contacts(
            request=[Contact()],
        )
        """
        _response = self._raw_client.create_contacts(request=request, request_options=request_options)
        return _response.data

    def find_do_not_contacts(
        self,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        prefix: typing.Optional[str] = None,
        campaign_id: typing.Optional[int] = None,
        source: typing.Optional[str] = None,
        call: typing.Optional[bool] = None,
        text: typing.Optional[bool] = None,
        inbound_call: typing.Optional[bool] = None,
        inbound_text: typing.Optional[bool] = None,
        number: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DoNotContactPage:
        """
        Searches for all Do Not Contact (DNC) objects created by user. These DoNotContact entries only affect calls/texts/campaigns on this account. Returns a paged list of DoNotContact objects

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        prefix : typing.Optional[str]
            Prefix (1-10 digits) of phone numbers

        campaign_id : typing.Optional[int]
            A campaign id which was used to send a message to a DNC number

        source : typing.Optional[str]
            A DNC source name to search for DNCs

        call : typing.Optional[bool]
            Show only Do-Not-Call numbers

        text : typing.Optional[bool]
            Show only Do-Not-Text numbers

        inbound_call : typing.Optional[bool]
            ~

        inbound_text : typing.Optional[bool]
            ~

        number : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            ~

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DoNotContactPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.find_do_not_contacts()
        """
        _response = self._raw_client.find_do_not_contacts(
            fields=fields,
            limit=limit,
            offset=offset,
            prefix=prefix,
            campaign_id=campaign_id,
            source=source,
            call=call,
            text=text,
            inbound_call=inbound_call,
            inbound_text=inbound_text,
            number=number,
            request_options=request_options,
        )
        return _response.data

    def add_do_not_contacts(
        self,
        *,
        call: typing.Optional[bool] = OMIT,
        inbound_call: typing.Optional[bool] = OMIT,
        inbound_text: typing.Optional[bool] = OMIT,
        numbers: typing.Optional[typing.Sequence[str]] = OMIT,
        source: typing.Optional[str] = OMIT,
        text: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add or update a list of Do Not Contact (DNC) contact entries. Can toggle whether the DNCs are enabled for calls/texts.

        Parameters
        ----------
        call : typing.Optional[bool]
            If set to true add all given numbers to Do-Not-Call list. Default value: true

        inbound_call : typing.Optional[bool]
            ~

        inbound_text : typing.Optional[bool]
            ~

        numbers : typing.Optional[typing.Sequence[str]]
            A list of phone numbers in E.164 format (11-digit), example: 12132000384, 14142777322

        source : typing.Optional[str]
            A list of new contact objects which need to be added. Default value: Api V2

        text : typing.Optional[bool]
            If set to true add all given numbers to Do-Not-Text list. Default value: true

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.add_do_not_contacts()
        """
        _response = self._raw_client.add_do_not_contacts(
            call=call,
            inbound_call=inbound_call,
            inbound_text=inbound_text,
            numbers=numbers,
            source=source,
            text=text,
            request_options=request_options,
        )
        return _response.data

    def delete_do_not_contacts_by_source(
        self, source: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete Do Not Contact (DNC) contact entries contained in source.

        Parameters
        ----------
        source : str
            Source associated with Do Not Contact (DNC) entry.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.delete_do_not_contacts_by_source(
            source="source",
        )
        """
        _response = self._raw_client.delete_do_not_contacts_by_source(source, request_options=request_options)
        return _response.data

    def get_universal_do_not_contacts(
        self,
        to_number: str,
        *,
        from_number: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ItemListUniversalDoNotContact:
        """
        Searches for a UniversalDoNotContact object for a given phone number. Shows whether inbound/outbound actions are allowed for a given number

        Parameters
        ----------
        to_number : str
            A required destination phone number in E.164 format (11-digit). Example: 12132000384

        from_number : typing.Optional[str]
            An optional destination/source number for DNC, specified in E.164 format (11-digit). Example: 12132000384

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ItemListUniversalDoNotContact
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.get_universal_do_not_contacts(
            to_number="toNumber",
        )
        """
        _response = self._raw_client.get_universal_do_not_contacts(
            to_number, from_number=from_number, fields=fields, request_options=request_options
        )
        return _response.data

    def get_do_not_contact(
        self, number: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DoNotContact:
        """
        Get Do Not Contact (DNC) object create by user. This DoNotContact entry only affects calls/texts/campaigns on this account.

        Parameters
        ----------
        number : str
            Number associated with Do Not Contact (DNC) entry.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DoNotContact
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.get_do_not_contact(
            number="number",
        )
        """
        _response = self._raw_client.get_do_not_contact(number, request_options=request_options)
        return _response.data

    def update_do_not_contact(
        self,
        number_: str,
        *,
        call: typing.Optional[bool] = OMIT,
        campaign_id: typing.Optional[int] = OMIT,
        created: typing.Optional[int] = OMIT,
        inbound_call: typing.Optional[bool] = OMIT,
        inbound_text: typing.Optional[bool] = OMIT,
        number: typing.Optional[str] = OMIT,
        source: typing.Optional[str] = OMIT,
        text: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update a Do Not Contact (DNC) contact entry. Can toggle whether the DNC is enabled for calls/texts.

        Parameters
        ----------
        number_ : str
            ~

        call : typing.Optional[bool]
            A number on Do-Not-Call list

        campaign_id : typing.Optional[int]
            An Id of a campaign which was used to send a message to DNC number

        created : typing.Optional[int]
            A time when a given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        inbound_call : typing.Optional[bool]
            ~

        inbound_text : typing.Optional[bool]
            ~

        number : typing.Optional[str]
            A single DNC number in E.164 format (11-digit). Example: 12132000384

        source : typing.Optional[str]
            The name of DNC source (can be the name of DNC list that user uploads to CallFire)

        text : typing.Optional[bool]
            A number on Do-Not-Text list

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.update_do_not_contact(
            number_="number",
        )
        """
        _response = self._raw_client.update_do_not_contact(
            number_,
            call=call,
            campaign_id=campaign_id,
            created=created,
            inbound_call=inbound_call,
            inbound_text=inbound_text,
            number=number,
            source=source,
            text=text,
            request_options=request_options,
        )
        return _response.data

    def delete_do_not_contact(self, number: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a Do Not Contact (DNC) contact entry.

        Parameters
        ----------
        number : str
            Number associated with Do Not Contact (DNC) entry.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.delete_do_not_contact(
            number="number",
        )
        """
        _response = self._raw_client.delete_do_not_contact(number, request_options=request_options)
        return _response.data

    def find_contact_lists(
        self,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        name: typing.Optional[str] = None,
        exact_match: typing.Optional[bool] = None,
        contact_count: typing.Optional[int] = None,
        order_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContactListPage:
        """
        Searches for all contact lists which are available for the current user. Returns a paged list of contact lists

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        name : typing.Optional[str]
            A name or a partial name of a contact list

        exact_match : typing.Optional[bool]
            ~

        contact_count : typing.Optional[int]
            ~

        order_by : typing.Optional[str]
            ~

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContactListPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.find_contact_lists()
        """
        _response = self._raw_client.find_contact_lists(
            fields=fields,
            limit=limit,
            offset=offset,
            name=name,
            exact_match=exact_match,
            contact_count=contact_count,
            order_by=order_by,
            request_options=request_options,
        )
        return _response.data

    def create_contact_list(
        self,
        *,
        fields: typing.Optional[str] = None,
        contact_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        contact_numbers: typing.Optional[typing.Sequence[str]] = OMIT,
        contact_numbers_field: typing.Optional[str] = OMIT,
        contacts: typing.Optional[typing.Sequence[Contact]] = OMIT,
        name: typing.Optional[str] = OMIT,
        use_custom_fields: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContactList:
        """
        Creates a contact list for use with campaigns using 1 of 3 inputs. A List of Contact objects, a list of String E.164 numbers, or a list of CallFire contactIds can be used as the data source for the created contact list. After contact list is added into the CallFire system, contact lists goes through seven system safeguards that check the accuracy and consistency of the data. For example, our system checks that contact number is formatted correctly, is valid, is not duplicated in another contact list, or is not added on a specific DNC list. You can configure to keep/merge or remove contacts which do not complies these rules. If contacts were not added to a contact list after the validation, this means the data needs to be properly formatted and corrected before calling this API

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        contact_ids : typing.Optional[typing.Sequence[int]]
            A list of ids of existing contacts in CallFire system

        contact_numbers : typing.Optional[typing.Sequence[str]]
            List of numbers in E.164 format (11-digit). Example: 12132000384

        contact_numbers_field : typing.Optional[str]
            A type of a phone number (homePhone, workPhone, mobilePhone). This parameter is used with contactNumbers and specifies which types of phone numbers are included to a contact list

        contacts : typing.Optional[typing.Sequence[Contact]]
            A list of new contact objects to be added

        name : typing.Optional[str]
            A name of a contact list

        use_custom_fields : typing.Optional[bool]
            A flag to indicate how to define property names for contacts. If true, uses the field and property names exactly as defined. If false will assign custom properties and fields to A, B, C, etc

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContactList
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.create_contact_list()
        """
        _response = self._raw_client.create_contact_list(
            fields=fields,
            contact_ids=contact_ids,
            contact_numbers=contact_numbers,
            contact_numbers_field=contact_numbers_field,
            contacts=contacts,
            name=name,
            use_custom_fields=use_custom_fields,
            request_options=request_options,
        )
        return _response.data

    def create_contact_list_from_file(
        self,
        *,
        file: core.File,
        name: typing.Optional[str] = OMIT,
        use_custom_fields: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        Creates a contact list to be used with campaigns through uploading a .csv file. Returns the id of created list

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        name : typing.Optional[str]
            A name of a contact list

        use_custom_fields : typing.Optional[bool]
            A flag to indicate how to define property names for contacts. If true, uses the field and property names exactly as defined. If false will assign custom properties and fields to A, B, C, etc

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceId
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.create_contact_list_from_file()
        """
        _response = self._raw_client.create_contact_list_from_file(
            file=file, name=name, use_custom_fields=use_custom_fields, request_options=request_options
        )
        return _response.data

    def get_contact_list(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ContactList:
        """
        Returns a single ContactList instance for a given contact list id

        Parameters
        ----------
        id : int
            An id of a contact list to return

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContactList
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.get_contact_list(
            id=1000000,
        )
        """
        _response = self._raw_client.get_contact_list(id, fields=fields, request_options=request_options)
        return _response.data

    def update_contact_list(
        self, id: int, *, name: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Updates contact list instance.

        Parameters
        ----------
        id : int
            An id of contact list to update

        name : typing.Optional[str]
            A name of a contact list

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.update_contact_list(
            id=1000000,
        )
        """
        _response = self._raw_client.update_contact_list(id, name=name, request_options=request_options)
        return _response.data

    def delete_contact_list(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes a contact list, included contacts will not be deleted.

        Parameters
        ----------
        id : int
            An id of the contact list to be deleted

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.delete_contact_list(
            id=1000000,
        )
        """
        _response = self._raw_client.delete_contact_list(id, request_options=request_options)
        return _response.data

    def get_contact_list_items(
        self,
        id: int,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContactPage:
        """
        Searches for all entries in a contact list with specified id. Returns a paged list of contact entries

        Parameters
        ----------
        id : int
            An id of a contact list

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContactPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.get_contact_list_items(
            id=1000000,
        )
        """
        _response = self._raw_client.get_contact_list_items(
            id, fields=fields, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def add_contact_list_items(
        self,
        id: int,
        *,
        contact_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        contact_numbers: typing.Optional[typing.Sequence[str]] = OMIT,
        contact_numbers_field: typing.Optional[str] = OMIT,
        contacts: typing.Optional[typing.Sequence[Contact]] = OMIT,
        use_custom_fields: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Adds contacts to a contact list. Available contact sources are: list of the contact entities, list of ids of existing contacts in user's account, list of phone numbers in E.164 format (11-digits)

        Parameters
        ----------
        id : int
            An id of a contact list

        contact_ids : typing.Optional[typing.Sequence[int]]
            A list of ids of existing contacts in CallFire system

        contact_numbers : typing.Optional[typing.Sequence[str]]
            A phone number in E.164 format (11-digit). Examples: 12132000384

        contact_numbers_field : typing.Optional[str]
            A type of phone number (homePhone, workPhone, mobilePhone). This parameter works together with contactNumbers and specifies which types of numbers are included to a list

        contacts : typing.Optional[typing.Sequence[Contact]]
            A list of new contact objects which need to be added

        use_custom_fields : typing.Optional[bool]
            A flag to indicate how to define property names for contacts. If true, uses the field and property names exactly as defined. If false will assign custom properties and fields to A, B, C, etc

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.add_contact_list_items(
            id=1000000,
        )
        """
        _response = self._raw_client.add_contact_list_items(
            id,
            contact_ids=contact_ids,
            contact_numbers=contact_numbers,
            contact_numbers_field=contact_numbers_field,
            contacts=contacts,
            use_custom_fields=use_custom_fields,
            request_options=request_options,
        )
        return _response.data

    def remove_contact_list_items(
        self,
        id: int,
        *,
        contact_id: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes contacts from a contact list. List the contact ids in request to delete multiple contacts with one request.

        Parameters
        ----------
        id : int
            A id of a contact list

        contact_id : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            An id of a contact entity in the CallFire system

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.remove_contact_list_items(
            id=1000000,
        )
        """
        _response = self._raw_client.remove_contact_list_items(
            id, contact_id=contact_id, request_options=request_options
        )
        return _response.data

    def remove_contact_list_item(
        self, id: int, contact_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a single contact from a contact list

        Parameters
        ----------
        id : int
            An id of a contact list

        contact_id : int
            An id of a contact

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.remove_contact_list_item(
            id=1000000,
            contact_id=1000000,
        )
        """
        _response = self._raw_client.remove_contact_list_item(id, contact_id, request_options=request_options)
        return _response.data

    def get_contact(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Contact:
        """
        Returns a Contact instance for a given contact id. Deleted contacts can be still retrieved but will be marked as deleted. Deleted contacts will not be shown in search request.

        Parameters
        ----------
        id : int
            An id of a contact

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Contact
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.get_contact(
            id=1000000,
        )
        """
        _response = self._raw_client.get_contact(id, fields=fields, request_options=request_options)
        return _response.data

    def update_contact(
        self,
        id_: int,
        *,
        deleted: typing.Optional[bool] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        external_system: typing.Optional[str] = OMIT,
        extra_phone1: typing.Optional[str] = OMIT,
        extra_phone2: typing.Optional[str] = OMIT,
        extra_phone3: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        home_phone: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        mobile_phone: typing.Optional[str] = OMIT,
        properties: typing.Optional[typing.Dict[str, str]] = OMIT,
        work_phone: typing.Optional[str] = OMIT,
        zipcode: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates a single contact instance with id specified. See [contact validation rules](https://www.callfire.com/help/docs/getting-started/managing-contacts/validating-contacts#section1)

        Parameters
        ----------
        id_ : int
            An id of a contact

        deleted : typing.Optional[bool]
            A deleted contact, deleted contacts are hidden from search results

        external_id : typing.Optional[str]
            An external id of a contact for syncing with external sources

        external_system : typing.Optional[str]
            External system that external id refers to

        extra_phone1 : typing.Optional[str]
            Phone number in E.164 format (11-digit). Example: 12132000384

        extra_phone2 : typing.Optional[str]
            Phone number in E.164 format (11-digit). Example: 12132000384

        extra_phone3 : typing.Optional[str]
            Phone number in E.164 format (11-digit). Example: 12132000384

        first_name : typing.Optional[str]
            A first name of a contact

        home_phone : typing.Optional[str]
            Phone number in E.164 format (11-digit). Example: 12132000384

        id : typing.Optional[int]
            An id of a contact

        last_name : typing.Optional[str]
            A last name of a contact

        mobile_phone : typing.Optional[str]
            Phone number in E.164 format (11-digit). Example: 12132000384

        properties : typing.Optional[typing.Dict[str, str]]
            Map of user-defined string properties for contact

        work_phone : typing.Optional[str]
            Phone number in E.164 format (11-digit). Example: 12132000384

        zipcode : typing.Optional[str]
            A Zip code of a contact

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.update_contact(
            id_=1000000,
        )
        """
        _response = self._raw_client.update_contact(
            id_,
            deleted=deleted,
            external_id=external_id,
            external_system=external_system,
            extra_phone1=extra_phone1,
            extra_phone2=extra_phone2,
            extra_phone3=extra_phone3,
            first_name=first_name,
            home_phone=home_phone,
            id=id,
            last_name=last_name,
            mobile_phone=mobile_phone,
            properties=properties,
            work_phone=work_phone,
            zipcode=zipcode,
            request_options=request_options,
        )
        return _response.data

    def delete_contact(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes a contact instance from account

        Parameters
        ----------
        id : int
            An Id of a contact

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.delete_contact(
            id=1000000,
        )
        """
        _response = self._raw_client.delete_contact(id, request_options=request_options)
        return _response.data

    def get_contact_history(
        self,
        id: int,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContactHistory:
        """
        Searches for all texts and calls attributed to a contact. Returns a list of calls and texts a contact has been involved with

        Parameters
        ----------
        id : int
            An Id of a contact

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContactHistory
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.contacts.get_contact_history(
            id=1000000,
        )
        """
        _response = self._raw_client.get_contact_history(
            id, limit=limit, offset=offset, fields=fields, request_options=request_options
        )
        return _response.data


class AsyncContactsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawContactsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawContactsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawContactsClient
        """
        return self._raw_client

    async def find_contacts(
        self,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        id: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        number: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        contact_list_id: typing.Optional[int] = None,
        property_name: typing.Optional[str] = None,
        property_value: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContactPage:
        """
        Find user's contacts by id, contact list, or on any property name. Returns a paged list of contacts

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        id : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            A list of contact IDs. If the id parameter is included, the other query parameters are ignored.

        number : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multiple contact numbers can be specified. If the number parameter is included, the other query parameters are ignored.

        contact_list_id : typing.Optional[int]
            Filters contacts by a particular contact list

        property_name : typing.Optional[str]
            Name of a contact property to search by

        property_value : typing.Optional[str]
            Value of a contact property to search by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContactPage
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.find_contacts()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_contacts(
            fields=fields,
            limit=limit,
            offset=offset,
            id=id,
            number=number,
            contact_list_id=contact_list_id,
            property_name=property_name,
            property_value=property_value,
            request_options=request_options,
        )
        return _response.data

    async def create_contacts(
        self, *, request: typing.Sequence[Contact], request_options: typing.Optional[RequestOptions] = None
    ) -> ResourceIdList:
        """
        Creates contacts in CallFire system. Only values from the next list can be used as external system parameter in contact creation: **NATION_BUILDER, SALES_FORCE_CONTACTS, SALES_FORCE_LEADS, SALES_FORCE_REPORTS, ZOHO, MAIL_CHIMP**. See [contacts validation rules](https://www.callfire.com/help/docs/getting-started/managing-contacts/validating-contacts#section1)

        Parameters
        ----------
        request : typing.Sequence[Contact]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceIdList
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Contact

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.create_contacts(
                request=[Contact()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_contacts(request=request, request_options=request_options)
        return _response.data

    async def find_do_not_contacts(
        self,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        prefix: typing.Optional[str] = None,
        campaign_id: typing.Optional[int] = None,
        source: typing.Optional[str] = None,
        call: typing.Optional[bool] = None,
        text: typing.Optional[bool] = None,
        inbound_call: typing.Optional[bool] = None,
        inbound_text: typing.Optional[bool] = None,
        number: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DoNotContactPage:
        """
        Searches for all Do Not Contact (DNC) objects created by user. These DoNotContact entries only affect calls/texts/campaigns on this account. Returns a paged list of DoNotContact objects

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        prefix : typing.Optional[str]
            Prefix (1-10 digits) of phone numbers

        campaign_id : typing.Optional[int]
            A campaign id which was used to send a message to a DNC number

        source : typing.Optional[str]
            A DNC source name to search for DNCs

        call : typing.Optional[bool]
            Show only Do-Not-Call numbers

        text : typing.Optional[bool]
            Show only Do-Not-Text numbers

        inbound_call : typing.Optional[bool]
            ~

        inbound_text : typing.Optional[bool]
            ~

        number : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            ~

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DoNotContactPage
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.find_do_not_contacts()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_do_not_contacts(
            fields=fields,
            limit=limit,
            offset=offset,
            prefix=prefix,
            campaign_id=campaign_id,
            source=source,
            call=call,
            text=text,
            inbound_call=inbound_call,
            inbound_text=inbound_text,
            number=number,
            request_options=request_options,
        )
        return _response.data

    async def add_do_not_contacts(
        self,
        *,
        call: typing.Optional[bool] = OMIT,
        inbound_call: typing.Optional[bool] = OMIT,
        inbound_text: typing.Optional[bool] = OMIT,
        numbers: typing.Optional[typing.Sequence[str]] = OMIT,
        source: typing.Optional[str] = OMIT,
        text: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add or update a list of Do Not Contact (DNC) contact entries. Can toggle whether the DNCs are enabled for calls/texts.

        Parameters
        ----------
        call : typing.Optional[bool]
            If set to true add all given numbers to Do-Not-Call list. Default value: true

        inbound_call : typing.Optional[bool]
            ~

        inbound_text : typing.Optional[bool]
            ~

        numbers : typing.Optional[typing.Sequence[str]]
            A list of phone numbers in E.164 format (11-digit), example: 12132000384, 14142777322

        source : typing.Optional[str]
            A list of new contact objects which need to be added. Default value: Api V2

        text : typing.Optional[bool]
            If set to true add all given numbers to Do-Not-Text list. Default value: true

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.add_do_not_contacts()


        asyncio.run(main())
        """
        _response = await self._raw_client.add_do_not_contacts(
            call=call,
            inbound_call=inbound_call,
            inbound_text=inbound_text,
            numbers=numbers,
            source=source,
            text=text,
            request_options=request_options,
        )
        return _response.data

    async def delete_do_not_contacts_by_source(
        self, source: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete Do Not Contact (DNC) contact entries contained in source.

        Parameters
        ----------
        source : str
            Source associated with Do Not Contact (DNC) entry.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.delete_do_not_contacts_by_source(
                source="source",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_do_not_contacts_by_source(source, request_options=request_options)
        return _response.data

    async def get_universal_do_not_contacts(
        self,
        to_number: str,
        *,
        from_number: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ItemListUniversalDoNotContact:
        """
        Searches for a UniversalDoNotContact object for a given phone number. Shows whether inbound/outbound actions are allowed for a given number

        Parameters
        ----------
        to_number : str
            A required destination phone number in E.164 format (11-digit). Example: 12132000384

        from_number : typing.Optional[str]
            An optional destination/source number for DNC, specified in E.164 format (11-digit). Example: 12132000384

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ItemListUniversalDoNotContact
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.get_universal_do_not_contacts(
                to_number="toNumber",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_universal_do_not_contacts(
            to_number, from_number=from_number, fields=fields, request_options=request_options
        )
        return _response.data

    async def get_do_not_contact(
        self, number: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DoNotContact:
        """
        Get Do Not Contact (DNC) object create by user. This DoNotContact entry only affects calls/texts/campaigns on this account.

        Parameters
        ----------
        number : str
            Number associated with Do Not Contact (DNC) entry.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DoNotContact
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.get_do_not_contact(
                number="number",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_do_not_contact(number, request_options=request_options)
        return _response.data

    async def update_do_not_contact(
        self,
        number_: str,
        *,
        call: typing.Optional[bool] = OMIT,
        campaign_id: typing.Optional[int] = OMIT,
        created: typing.Optional[int] = OMIT,
        inbound_call: typing.Optional[bool] = OMIT,
        inbound_text: typing.Optional[bool] = OMIT,
        number: typing.Optional[str] = OMIT,
        source: typing.Optional[str] = OMIT,
        text: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update a Do Not Contact (DNC) contact entry. Can toggle whether the DNC is enabled for calls/texts.

        Parameters
        ----------
        number_ : str
            ~

        call : typing.Optional[bool]
            A number on Do-Not-Call list

        campaign_id : typing.Optional[int]
            An Id of a campaign which was used to send a message to DNC number

        created : typing.Optional[int]
            A time when a given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        inbound_call : typing.Optional[bool]
            ~

        inbound_text : typing.Optional[bool]
            ~

        number : typing.Optional[str]
            A single DNC number in E.164 format (11-digit). Example: 12132000384

        source : typing.Optional[str]
            The name of DNC source (can be the name of DNC list that user uploads to CallFire)

        text : typing.Optional[bool]
            A number on Do-Not-Text list

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.update_do_not_contact(
                number_="number",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_do_not_contact(
            number_,
            call=call,
            campaign_id=campaign_id,
            created=created,
            inbound_call=inbound_call,
            inbound_text=inbound_text,
            number=number,
            source=source,
            text=text,
            request_options=request_options,
        )
        return _response.data

    async def delete_do_not_contact(
        self, number: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a Do Not Contact (DNC) contact entry.

        Parameters
        ----------
        number : str
            Number associated with Do Not Contact (DNC) entry.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.delete_do_not_contact(
                number="number",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_do_not_contact(number, request_options=request_options)
        return _response.data

    async def find_contact_lists(
        self,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        name: typing.Optional[str] = None,
        exact_match: typing.Optional[bool] = None,
        contact_count: typing.Optional[int] = None,
        order_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContactListPage:
        """
        Searches for all contact lists which are available for the current user. Returns a paged list of contact lists

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        name : typing.Optional[str]
            A name or a partial name of a contact list

        exact_match : typing.Optional[bool]
            ~

        contact_count : typing.Optional[int]
            ~

        order_by : typing.Optional[str]
            ~

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContactListPage
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.find_contact_lists()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_contact_lists(
            fields=fields,
            limit=limit,
            offset=offset,
            name=name,
            exact_match=exact_match,
            contact_count=contact_count,
            order_by=order_by,
            request_options=request_options,
        )
        return _response.data

    async def create_contact_list(
        self,
        *,
        fields: typing.Optional[str] = None,
        contact_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        contact_numbers: typing.Optional[typing.Sequence[str]] = OMIT,
        contact_numbers_field: typing.Optional[str] = OMIT,
        contacts: typing.Optional[typing.Sequence[Contact]] = OMIT,
        name: typing.Optional[str] = OMIT,
        use_custom_fields: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContactList:
        """
        Creates a contact list for use with campaigns using 1 of 3 inputs. A List of Contact objects, a list of String E.164 numbers, or a list of CallFire contactIds can be used as the data source for the created contact list. After contact list is added into the CallFire system, contact lists goes through seven system safeguards that check the accuracy and consistency of the data. For example, our system checks that contact number is formatted correctly, is valid, is not duplicated in another contact list, or is not added on a specific DNC list. You can configure to keep/merge or remove contacts which do not complies these rules. If contacts were not added to a contact list after the validation, this means the data needs to be properly formatted and corrected before calling this API

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        contact_ids : typing.Optional[typing.Sequence[int]]
            A list of ids of existing contacts in CallFire system

        contact_numbers : typing.Optional[typing.Sequence[str]]
            List of numbers in E.164 format (11-digit). Example: 12132000384

        contact_numbers_field : typing.Optional[str]
            A type of a phone number (homePhone, workPhone, mobilePhone). This parameter is used with contactNumbers and specifies which types of phone numbers are included to a contact list

        contacts : typing.Optional[typing.Sequence[Contact]]
            A list of new contact objects to be added

        name : typing.Optional[str]
            A name of a contact list

        use_custom_fields : typing.Optional[bool]
            A flag to indicate how to define property names for contacts. If true, uses the field and property names exactly as defined. If false will assign custom properties and fields to A, B, C, etc

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContactList
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.create_contact_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_contact_list(
            fields=fields,
            contact_ids=contact_ids,
            contact_numbers=contact_numbers,
            contact_numbers_field=contact_numbers_field,
            contacts=contacts,
            name=name,
            use_custom_fields=use_custom_fields,
            request_options=request_options,
        )
        return _response.data

    async def create_contact_list_from_file(
        self,
        *,
        file: core.File,
        name: typing.Optional[str] = OMIT,
        use_custom_fields: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        Creates a contact list to be used with campaigns through uploading a .csv file. Returns the id of created list

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        name : typing.Optional[str]
            A name of a contact list

        use_custom_fields : typing.Optional[bool]
            A flag to indicate how to define property names for contacts. If true, uses the field and property names exactly as defined. If false will assign custom properties and fields to A, B, C, etc

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceId
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.create_contact_list_from_file()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_contact_list_from_file(
            file=file, name=name, use_custom_fields=use_custom_fields, request_options=request_options
        )
        return _response.data

    async def get_contact_list(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ContactList:
        """
        Returns a single ContactList instance for a given contact list id

        Parameters
        ----------
        id : int
            An id of a contact list to return

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContactList
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.get_contact_list(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_contact_list(id, fields=fields, request_options=request_options)
        return _response.data

    async def update_contact_list(
        self, id: int, *, name: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Updates contact list instance.

        Parameters
        ----------
        id : int
            An id of contact list to update

        name : typing.Optional[str]
            A name of a contact list

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.update_contact_list(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_contact_list(id, name=name, request_options=request_options)
        return _response.data

    async def delete_contact_list(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes a contact list, included contacts will not be deleted.

        Parameters
        ----------
        id : int
            An id of the contact list to be deleted

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.delete_contact_list(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_contact_list(id, request_options=request_options)
        return _response.data

    async def get_contact_list_items(
        self,
        id: int,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContactPage:
        """
        Searches for all entries in a contact list with specified id. Returns a paged list of contact entries

        Parameters
        ----------
        id : int
            An id of a contact list

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContactPage
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.get_contact_list_items(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_contact_list_items(
            id, fields=fields, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def add_contact_list_items(
        self,
        id: int,
        *,
        contact_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        contact_numbers: typing.Optional[typing.Sequence[str]] = OMIT,
        contact_numbers_field: typing.Optional[str] = OMIT,
        contacts: typing.Optional[typing.Sequence[Contact]] = OMIT,
        use_custom_fields: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Adds contacts to a contact list. Available contact sources are: list of the contact entities, list of ids of existing contacts in user's account, list of phone numbers in E.164 format (11-digits)

        Parameters
        ----------
        id : int
            An id of a contact list

        contact_ids : typing.Optional[typing.Sequence[int]]
            A list of ids of existing contacts in CallFire system

        contact_numbers : typing.Optional[typing.Sequence[str]]
            A phone number in E.164 format (11-digit). Examples: 12132000384

        contact_numbers_field : typing.Optional[str]
            A type of phone number (homePhone, workPhone, mobilePhone). This parameter works together with contactNumbers and specifies which types of numbers are included to a list

        contacts : typing.Optional[typing.Sequence[Contact]]
            A list of new contact objects which need to be added

        use_custom_fields : typing.Optional[bool]
            A flag to indicate how to define property names for contacts. If true, uses the field and property names exactly as defined. If false will assign custom properties and fields to A, B, C, etc

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.add_contact_list_items(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_contact_list_items(
            id,
            contact_ids=contact_ids,
            contact_numbers=contact_numbers,
            contact_numbers_field=contact_numbers_field,
            contacts=contacts,
            use_custom_fields=use_custom_fields,
            request_options=request_options,
        )
        return _response.data

    async def remove_contact_list_items(
        self,
        id: int,
        *,
        contact_id: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes contacts from a contact list. List the contact ids in request to delete multiple contacts with one request.

        Parameters
        ----------
        id : int
            A id of a contact list

        contact_id : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            An id of a contact entity in the CallFire system

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.remove_contact_list_items(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_contact_list_items(
            id, contact_id=contact_id, request_options=request_options
        )
        return _response.data

    async def remove_contact_list_item(
        self, id: int, contact_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a single contact from a contact list

        Parameters
        ----------
        id : int
            An id of a contact list

        contact_id : int
            An id of a contact

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.remove_contact_list_item(
                id=1000000,
                contact_id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_contact_list_item(id, contact_id, request_options=request_options)
        return _response.data

    async def get_contact(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Contact:
        """
        Returns a Contact instance for a given contact id. Deleted contacts can be still retrieved but will be marked as deleted. Deleted contacts will not be shown in search request.

        Parameters
        ----------
        id : int
            An id of a contact

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Contact
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.get_contact(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_contact(id, fields=fields, request_options=request_options)
        return _response.data

    async def update_contact(
        self,
        id_: int,
        *,
        deleted: typing.Optional[bool] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        external_system: typing.Optional[str] = OMIT,
        extra_phone1: typing.Optional[str] = OMIT,
        extra_phone2: typing.Optional[str] = OMIT,
        extra_phone3: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        home_phone: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        mobile_phone: typing.Optional[str] = OMIT,
        properties: typing.Optional[typing.Dict[str, str]] = OMIT,
        work_phone: typing.Optional[str] = OMIT,
        zipcode: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates a single contact instance with id specified. See [contact validation rules](https://www.callfire.com/help/docs/getting-started/managing-contacts/validating-contacts#section1)

        Parameters
        ----------
        id_ : int
            An id of a contact

        deleted : typing.Optional[bool]
            A deleted contact, deleted contacts are hidden from search results

        external_id : typing.Optional[str]
            An external id of a contact for syncing with external sources

        external_system : typing.Optional[str]
            External system that external id refers to

        extra_phone1 : typing.Optional[str]
            Phone number in E.164 format (11-digit). Example: 12132000384

        extra_phone2 : typing.Optional[str]
            Phone number in E.164 format (11-digit). Example: 12132000384

        extra_phone3 : typing.Optional[str]
            Phone number in E.164 format (11-digit). Example: 12132000384

        first_name : typing.Optional[str]
            A first name of a contact

        home_phone : typing.Optional[str]
            Phone number in E.164 format (11-digit). Example: 12132000384

        id : typing.Optional[int]
            An id of a contact

        last_name : typing.Optional[str]
            A last name of a contact

        mobile_phone : typing.Optional[str]
            Phone number in E.164 format (11-digit). Example: 12132000384

        properties : typing.Optional[typing.Dict[str, str]]
            Map of user-defined string properties for contact

        work_phone : typing.Optional[str]
            Phone number in E.164 format (11-digit). Example: 12132000384

        zipcode : typing.Optional[str]
            A Zip code of a contact

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.update_contact(
                id_=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_contact(
            id_,
            deleted=deleted,
            external_id=external_id,
            external_system=external_system,
            extra_phone1=extra_phone1,
            extra_phone2=extra_phone2,
            extra_phone3=extra_phone3,
            first_name=first_name,
            home_phone=home_phone,
            id=id,
            last_name=last_name,
            mobile_phone=mobile_phone,
            properties=properties,
            work_phone=work_phone,
            zipcode=zipcode,
            request_options=request_options,
        )
        return _response.data

    async def delete_contact(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes a contact instance from account

        Parameters
        ----------
        id : int
            An Id of a contact

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.delete_contact(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_contact(id, request_options=request_options)
        return _response.data

    async def get_contact_history(
        self,
        id: int,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContactHistory:
        """
        Searches for all texts and calls attributed to a contact. Returns a list of calls and texts a contact has been involved with

        Parameters
        ----------
        id : int
            An Id of a contact

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContactHistory
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.contacts.get_contact_history(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_contact_history(
            id, limit=limit, offset=offset, fields=fields, request_options=request_options
        )
        return _response.data
