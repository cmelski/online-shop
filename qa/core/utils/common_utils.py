import json

from qa.core.utils.logging_utils import get_logger

logger = get_logger(__name__)
from pydantic import ValidationError


def validate_response(model, data: dict):
    try:
        return model.model_validate(data)

    except ValidationError as e:

        logger.error(
            "\nSchema validation failed\n"
            "Model: %s\n\n"
            "Expected fields:\n%s\n\n"
            "Received:\n%s\n\n"
            "Errors:\n%s",
            model.__name__,
            list(model.model_fields.keys()),
            json.dumps(data, indent=2),
            json.dumps(e.errors(), indent=2)
        )

        raise
