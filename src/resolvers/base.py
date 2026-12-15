from abc import ABC, abstractmethod
from common.models import ProductSnapshot, Watch

class Resolver(ABC):
    """ Turns a watched product into a ProductSnapshot. """

    store: str

    @abstractmethod
    def can_handle(self, url: str) -> bool:
        """returns true if this resolver can handle the given URL"""

    @abstractmethod
    def resolve(self, watch: Watch) -> ProductSnapshot:
        """returns a ProductSnapshot for the given Watch, or raises an exception if the product cannot be resolved"""

    # src/resolvers/base.py
class ResolverError(Exception):
    """A resolver couldn't read a product (blocked, changed, missing...)."""