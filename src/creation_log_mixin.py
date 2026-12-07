"""Переиспользуемое представление и журнал создания объектов."""


class CreationLogMixin:
    """Печатать фактический класс и его параметры после инициализации."""

    _repr_fields: tuple[str, ...] = ()

    def __init__(self) -> None:
        """Продолжить цепочку и записать одно сообщение о создании."""
        super().__init__()
        print(repr(self))

    def __repr__(self) -> str:
        """Вернуть представление с параметрами в порядке конструктора."""
        parameters = ", ".join(
            repr(getattr(self, field)) for field in self._repr_fields
        )
        return f"{type(self).__name__}({parameters})"
