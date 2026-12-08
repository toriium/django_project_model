from django.contrib.admin.models import ADDITION, LogEntry
from django.contrib.auth.models import User
from pydantic import BaseModel, ValidationError


def log_admin_addition(user: User, instance, change_message: str):
    if not user.is_authenticated:
        return

    LogEntry.objects.log_actions(
        user_id=user.pk,
        queryset=instance.__class__.objects.filter(pk=instance.pk),
        action_flag=ADDITION,
        change_message=change_message,
        single_object=True,
    )

def validate_model[T: BaseModel](model: type[T], data: dict) -> tuple[T | None, str | None]:
    try:
        return model.model_validate(data), None
    except ValidationError as e:
        errors = []
        for error in e.errors():
            field = ".".join(str(loc) for loc in error["loc"]) or "root"
            errors.append(f"{field}: {error['msg']}")
        return None, "; ".join(errors)