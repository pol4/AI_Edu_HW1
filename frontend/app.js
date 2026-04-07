document.addEventListener("DOMContentLoaded", () => {
    const questionsDiv = document.getElementById("questions");
    const submitButton = document.getElementById("submit");

    // Fetch questions from the backend
    fetch("/questions")
        .then(response => response.json())
        .then(questions => {
            questions.forEach((question, index) => {
                const questionElement = document.createElement("div");
                questionElement.innerHTML = `
                    <label for="question-${index}">${question}</label>
                    <input type="text" id="question-${index}" name="question-${index}">
                `;
                questionsDiv.appendChild(questionElement);
            });
        });

    // Submit answers
    submitButton.addEventListener("click", () => {
        const answers = [];
        const inputs = document.querySelectorAll("#questions input");
        inputs.forEach((input, index) => {
            const question = document.querySelector(`label[for="${input.id}"]`).innerText;
            answers.push({ question: question, answer: input.value });
        });

        fetch("/answers", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify(answers),
        })
        .then(response => response.json())
        .then(data => {
            alert(data.message);
        });
    });
});
