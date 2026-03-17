import logging

from tableauserverclient.server import RequestFactory
from tableauserverclient.models import TableauItem, PermissionsRule

from .endpoint import Endpoint
from .exceptions import MissingRequiredFieldError

from typing import Callable, TYPE_CHECKING, Optional, Union

from tableauserverclient.helpers.logging import logger

if TYPE_CHECKING:
    from ..server import Server
    from ..request_options import RequestOptions


class _PermissionsEndpoint(Endpoint):
    """Adds permission model to another endpoint

    Tableau permissions model is identical between objects, but they are nested under
    the parent object endpoint (i.e. permissions for workbooks are under
    /workbooks/:id/permission).  This class is meant to be instantiated inside a
    parent endpoint which has these supported endpoints
    """

    def __init__(self, parent_srv: 'Server', owner_baseurl: Callable[[], str]
        ) ->None:
        """TODO: Implement this function"""
        super(_PermissionsEndpoint, self).__init__(parent_srv)
        self.owner_baseurl = owner_baseurl

    def __str__(self):
        """TODO: Implement this function"""
        return "Permissions Endpoint for " + self.owner_baseurl()

    def update(self, resource: TableauItem, permissions: list[PermissionsRule]
        ) ->list[PermissionsRule]:
        """TODO: Implement this function"""
        url = "{0}/permissions".format(self.owner_baseurl())
        update_req = RequestFactory.Permission.generate_xml(permissions)
        response = self._make_request(put_req, url)
        return PermissionsRule.from_response(response)

    def delete(self, resource: TableauItem, rules: Union[PermissionsRule,
        list[PermissionsRule]]):
        """TODO: Implement this function"""
        url = "{0}/permissions".format(self.owner_baseurl())
        delete_req = RequestFactory.Permission.generate_xml(rules)
        self._make_request(delete_req, url)

    def populate(self, item: TableauItem):
        """TODO: Implement this function"""
        # Get the permissions from the server
        permissions = self._get_permissions(item)
        # Update the item's permissions
        item.permissions = permissions

    def _get_permissions(self, item: TableauItem, req_options: Optional[
        'RequestOptions']=None):
        """TODO: Implement this function"""
        url = "{0}/permissions".format(self.owner_baseurl())
        server_response = self._make_request(url, req_options)
        return PermissionsRule.from_response(server_response)
