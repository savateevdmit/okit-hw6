# Vulture parses these member references. The file is not imported at runtime.
from javaobj import JavaClass, JavaObject

from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client

# Public interface and client methods that have no internal call sites in src/.
IAuthorizationSource.ping
ApiClient.ping
Client.get_account_manager
OperationResponse.ACCOUNT_MANAGER_RESPONSE
OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE
OperationResponse.UNDEFINED_ERROR_RESPONSE
OperationResponse.SUCCEED_RESPONSE
OperationResponse.NO_MONEY_RESPONSE
OperationResponse.ENCODING_ERROR_RESPONSE

# Read by javaobj when writing a Java ObjectOutputStream class descriptor.
JavaClass.serialVersionUID
JavaClass.fields_names
JavaClass.fields_types
JavaClass.superclass
JavaObject.classdesc
