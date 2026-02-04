async function askQuestion() {

    let input = document.getElementById("question");
    let question = input.value.trim();

    if (!question) return;

    let chatBox = document.getElementById("chat-box");

    chatBox.innerHTML += `<div class="user">${question}</div>`;
    input.value = "";

    try {
        let response = await fetch("http://127.0.0.1:8000/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        let data = await response.json();

        chatBox.innerHTML += `<div class="bot">${data.answer}</div>`;
    }
    catch (err) {
        chatBox.innerHTML += `<div class="bot">❌ Server Error</div>`;
        console.log(err);
    }
}
