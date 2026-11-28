from datetime import datetime
from abc import ABCMeta


class ModelMeta(ABCMeta):

    def __new__(mcs, name, bases, namespace):

        timestamp = datetime.now()

        namespace["created_at"] = timestamp
        namespace["updated_at"] = timestamp

        return super().__new__(
            mcs, name, bases, namespace
        )

    def __call__(cls, *args, **kwargs):

        instance = super().__call__(*args, **kwargs)

        instance.created_at = datetime.now()
        instance.updated_at = instance.created_at

        return instance