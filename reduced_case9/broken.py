from . import AttrDict
from .base import Base


class Broken(Base):
    attrs: AttrDict = AttrDict({"x": True})
