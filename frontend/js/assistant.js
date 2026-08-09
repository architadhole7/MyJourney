const assistantForm =
    document.getElementById("assistantForm");

const assistantInput =
    document.getElementById("assistantInput");

const chatMessages =
    document.getElementById("chatMessages");


function addMessage(text, type) {

    const message = document.createElement("div");

    message.className =
        type === "user"
            ? "user-message"
            : "assistant-message";

    message.textContent = text;

    chatMessages.appendChild(message);

    chatMessages.scrollTop =
        chatMessages.scrollHeight;
}


async function sendQuery(query) {

    if (!query.trim()) {
        return;
    }

    addMessage(query, "user");

    assistantInput.value = "";

    try {

        const result = await apiRequest(
            "/api/assistant/",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    query: query
                })
            }
        );

        addMessage(
            result.response,
            "assistant"
        );

    } catch (error) {

        addMessage(
            `Sorry, something went wrong: ${error.message}`,
            "assistant"
        );
    }
}


assistantForm.addEventListener(
    "submit",
    (event) => {

        event.preventDefault();

        sendQuery(
            assistantInput.value
        );
    }
);


document
    .querySelectorAll(".suggestions button")
    .forEach((button) => {

        button.addEventListener(
            "click",
            () => {

                sendQuery(
                    button.dataset.query
                );

            }
        );

    });