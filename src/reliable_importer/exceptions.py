class ImportAppError(Exception):
    """Очікувана помилка застосунку."""


class ConfigError(ImportAppError):
    """Конфігурацію не можна застосувати."""


class InputError(ImportAppError):
    """Не вдалося прочитати вхідний файл."""


class RecordValidationError(ImportAppError):
    """Запис не відповідає правилам магазину."""


class ExportError(ImportAppError):
    """Не вдалося опублікувати результат."""
