"""Private globals can be checked independently of public globals."""
__all__ = ["_EXPORTED"]
_EXPORTED = 1
PUBLIC = 1
_UNUSED = 2  # [unused-private-global]
__PRIVATE: int = 3  # [unused-private-global]
_USED = 4
__version__ = "1"
print(_USED)
