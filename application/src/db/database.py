from application.src.core.models.user import UserOrmModel

__all__ = ("Database", )


class Database:
    __MODEL = UserOrmModel
    __VAULT: list[__MODEL] = [
        UserOrmModel(
            username="admin",
            role="admin",
            hashed_password="$argon2id$v=19$m=65536,t=3,p=4$DsEYg7CW0rrX+v9/z7l3bg$5Vr0Z1uZvaFDK3nAY/p8i/4S1hVPrKSs6oBuwoNwYWI",
        )
    ]

    @property
    def vault(self) -> list[UserOrmModel]:
        return self.__VAULT
