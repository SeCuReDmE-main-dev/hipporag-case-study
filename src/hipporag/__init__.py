def __getattr__(name):
    if name == "HippoRAG":
        from .HippoRAG import HippoRAG

        return HippoRAG
    raise AttributeError(name)


__all__ = ["HippoRAG"]
