# Мини-анкета

Это простое full-stack приложение, состоящее из backend и frontend.

## Функциональность

*   Backend предоставляет API для получения списка вопросов и отправки ответов.
*   Frontend загружает вопросы, отображает их пользователю и отправляет ответы на backend.
*   Ответы хранятся в памяти backend и привязаны к имени пользователя.

## Архитектура

*   **Backend**: Python с FastAPI.
*   **Frontend**: HTML и JavaScript.
*   **Развертывание**: Kubernetes.

## API

*   `GET /questions`: Возвращает список вопросов. Первый вопрос всегда "What is your name?".
*   `POST /answers`: Принимает список ответов. Первый ответ используется как имя пользователя.
*   `GET /answers/{username}`: Возвращает ответы для конкретного пользователя.
*   `GET /health`: Эндпоинт для проверки работоспособности.

## Локальный запуск

1.  **Требования**:
    *   Python 3.9+
    *   `pip` для управления пакетами.

2.  **Клонируйте репозиторий**:
    ```bash
    git clone https://github.com/pol4/AI_Edu_HW1.git
    cd AI_Edu_HW1
    ```

3.  **Настройте окружение**:
    *   Создайте виртуальное окружение:
        ```bash
        python -m venv .venv
        source .venv/bin/activate
        ```
    *   Установите зависимости:
        ```bash
        pip install -r backend/requirements.txt
        ```
    *   Создайте файл `.env` из примера:
        ```bash
        cp .env.example .env
        ```
    *   (Опционально) Измените вопросы в файле `.env`.

4.  **Запустите приложение**:
    ```bash
    sh local.sh
    ```
    Приложение будет доступно по адресу `http://localhost:8000`.

## Развертывание в Kubernetes

1.  **Требования**:
    *   `docker`
    *   `kubectl`
    *   Работающий кластер Kubernetes (например, Minikube, Docker Desktop).

2.  **Соберите Docker-образ**:
    Из корневой директории проекта выполните:
    ```bash
    docker build -t mini-anketa:latest .
    ```
    *(Примечание: Если вы используете Minikube, вам может потребоваться загрузить образ в Docker-демон кластера: `minikube image load mini-anketa:latest`)*

3.  **Примените манифесты Kubernetes**:
    ```bash
    kubectl apply -f k8s/deployment.yaml
    kubectl apply -f k8s/service.yaml
    ```

4.  **Получите доступ к приложению**:
    *   Найдите порт, на котором открыт сервис:
        ```bash
        kubectl get service app-service
        ```
    *   Если вы используете Minikube, вы можете получить URL напрямую:
        ```bash
        minikube service app-service
        ```
    Эта команда откроет приложение в вашем браузере.
