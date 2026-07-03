console.log("chatbot.js loaded");

document.addEventListener("DOMContentLoaded", function () {

    const sendBtn = document.getElementById("sendBtn");
    const input = document.getElementById("userInput");

    sendBtn.addEventListener("click", sendMessage);

    input.addEventListener("keypress", function(e){
        if(e.key === "Enter"){
            sendMessage();
        }
    });

});

async function sendMessage(){

    const input = document.getElementById("userInput");
    const chatBox = document.getElementById("chatBox");

    const message = input.value.trim();

    if(message === ""){
        return;
    }

    chatBox.innerHTML += `
        <div class="message user-message">
            <div class="message-content">
                <p>${message}</p>
            </div>
        </div>
    `;

    input.value = "";

    try{

        const response = await fetch("/chat/",{
            method:"POST",
            headers:{
                "Content-Type":"application/json"
            },
            body:JSON.stringify({
                message:message
            })
        });

        const data = await response.json();

        chatBox.innerHTML += `
            <div class="message bot-message">
                <div class="avatar">
                    <i class="fa-solid fa-robot"></i>
                </div>

                <div class="message-content">
                    <p>${data.response}</p>
                </div>
            </div>
        `;

        chatBox.scrollTop = chatBox.scrollHeight;

    }catch(error){
        console.error(error);
        alert("Unable to connect to the chatbot.");
    }

}