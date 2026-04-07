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
