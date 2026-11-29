# FastAPICourseLesson24

# Задание по программированию с углублением в тему:

    Это задание продвинутого уровня. Оно предполагает изучение дополнительных материалов, которые помогут вам найти решение. Прочитайте предложенные источники, разберитесь с новой информацией и попробуйте применить её на практике.

В предыдущем задании вы реализовали базовую RBAC‑логику с декоратором для проверки ролей пользователей. Теперь требуется дополнить ваше приложение следующей доработкой — ввести ролевое ограничение скорости запросов (rate limiting) с помощью SlowAPI или FastAPI‑Limiter, сохранив при этом текущие проверки доступа через @PermissionChecker.
Что нужно доработать

    Установка библиотеки
    Выберите одну из библиотек и установите её через pip:

        SlowAPI:

        pip install slowapi

                              
                          
                          

        FastAPI‑Limiter:

        pip install fastapi-limiter

                              
                          
                          

    Инициализация лимитера
    Добавьте в main.py общую настройку rate limiter’а: сконфигурируйте объект лимитера и зарегистрируйте его в приложении.

    Зависимость для динамического выбора квоты
    Определите функцию‑зависимость

    def get_rate_limit_by_role(current_user = Depends(get_current_user)) -> str:
        ...

                          
                      
                      

    которая, глядя на список ролей пользователя, возвращает строковое ограничение:

        для администраторов — "1000/minute",

        для обычных пользователей — "20/minute",

        для гостей — "5/minute".

    Применение декораторов к маршрутам
    На каждый защищённый маршрут (например, /protected_resource, /admin, /user, /guest) повесьте два декоратора:

        @PermissionChecker([...]) — сначала проверяется, имеет ли пользователь право заходить на эндпоинт;

        декоратор из выбранной библиотеки — только если PermissionChecker пропустил запрос, к нему применится rate limiting.
        Таким образом, если доступ запрещён — лимитер не будет учитывать этот запрос, а если разрешён — лимит будет проверен согласно роли.

    Обработка превышения квоты
    Проверьте, что при превышении выделенной пользователю квоты API возвращает HTTP 429 Too Many Requests с соответствующим сообщением об ошибке.

Рекомендуемые материалы

    SlowAPI Docs: https://slowapi.readthedocs.io/

    SlowAPI API Reference (описание limit с callable): https://slowapi.readthedocs.io/en/latest/api/

    FastAPI‑Limiter Quick Start: https://pypi.org/project/fastapi-limiter/

    FastAPI‑Limiter GitHub (пример использования RateLimiter): https://github.com/long2ice/fastapi-limiter

    StackOverflow: кастомный key_func в SlowAPI: https://stackoverflow.com/questions/70643715/fastapi-slowapi-dynamic-rate-limit-using-keyfunc

    StackOverflow: HTTP 429 Too Many Requests при rate limiting: https://stackoverflow.com/questions/65491184/ratelimit-in-fastapi

Что вы узнаете

    Как комбинировать два декоратора (PermissionChecker и rate limiter) на одном маршруте.

    Как быстро настроить и интегрировать rate limiting в FastAPI с помощью SlowAPI или FastAPI‑Limiter.

    Как создавать callable‑зависимость get_rate_limit_by_role для динамической выдачи квот в зависимости от роли пользователя.

    Основы защиты вашего API от перегрузок и злоупотреблений с помощью HTTP 429.


# Запуск

0. Создайте .env файл в application/src/core/config (см. env.example) 
1. make build - создаст образ из Dockerfile
2. make run - запуск контейнера из образа
3. make logs - просмотр логов внутри контейнера
4. http://localhost:8000/api/v1/docs

make stop - остановка контейнера

make start - запуск контейнера

make clean - удаление контейнера и образа

P.S. Для тестирования API используйте Postman
