# Mini-Anketa

This is a simple full-stack application consisting of a backend and a frontend.

## Functionality

*   The backend provides an API to get a list of questions and to post answers.
*   The frontend fetches the questions, displays them to the user, and sends the answers back to the backend.
*   The answers are stored in the backend's memory, associated with a username.

## Architecture

*   **Backend**: Python with FastAPI.
*   **Frontend**: HTML and JavaScript.
*   **Deployment**: Kubernetes.

## API

*   `GET /questions`: Returns a list of questions. The first question is always "What is your name?".
*   `POST /answers`: Accepts a list of answers. The first answer is used as the username.
*   `GET /answers/{username}`: Returns the answers for a specific user.
*   `GET /health`: Health check endpoint.

## Local Launch

1.  **Prerequisites**:
    *   Python 3.9+
    *   `pip` for package management.

2.  **Clone the repository**:
    ```bash
    git clone https://github.com/pol4/AI_Edu_HW1.git
    cd AI_Edu_HW1
    ```

3.  **Set up the environment**:
    *   Create a virtual environment:
        ```bash
        python -m venv .venv
        source .venv/bin/activate
        ```
    *   Install dependencies:
        ```bash
        pip install -r backend/requirements.txt
        ```
    *   Create a `.env` file from the example:
        ```bash
        cp .env.example .env
        ```
    *   (Optional) Modify the questions in the `.env` file.

4.  **Run the application**:
    ```bash
    sh local.sh
    ```
    The application will be available at `http://localhost:8000`.

## Kubernetes Deployment

1.  **Prerequisites**:
    *   `docker`
    *   `kubectl`
    *   A running Kubernetes cluster (e.g., Minikube, Docker Desktop).

2.  **Build the Docker image**:
    From the root of the project, run:
    ```bash
    docker build -t mini-anketa:latest .
    ```
    *(Note: If you are using Minikube, you might need to load the image into the cluster's Docker daemon: `minikube image load mini-anketa:latest`)*

3.  **Apply the Kubernetes manifests**:
    ```bash
    kubectl apply -f k8s/deployment.yaml
    kubectl apply -f k8s/service.yaml
    ```

4.  **Access the application**:
    *   Find the port the service is exposed on:
        ```bash
        kubectl get service app-service
        ```
    *   If using Minikube, you can get the URL directly:
        ```bash
        minikube service app-service
        ```
    This will open the application in your browser.
