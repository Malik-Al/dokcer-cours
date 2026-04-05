

from app.route.dto.schema import CreateUserRequest, CreateUserResponse


class UserService:
    def create_user(self, data: CreateUserRequest) -> CreateUserResponse:
        return CreateUserResponse(
            id=1,
            name=data.name,
            email=data.email,
            age=data.age,
            message=f"Пользователь {data.name} успешно создан",
        )