FROM python:3.13-alpine

WORKDIR /fastapi_course_lesson_24

COPY ./application /fastapi_course_lesson_24/application
COPY pyproject.toml /fastapi_course_lesson_24/
COPY uv.lock /fastapi_course_lesson_24/

RUN pip install uv
RUN uv sync

EXPOSE 80

CMD ["uv", "run", "uvicorn", "application.run:app", "--host", "0.0.0.0", "--port", "80"]
