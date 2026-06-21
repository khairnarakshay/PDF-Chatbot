function addMessage(message, sender) {
    const chatContainer = document.getElementById("chatContainer");
    if (!chatContainer) return null;

    // Structural flex wrapper
    const wrapper = document.createElement("div");
    wrapper.classList.add("d-flex", "w-100", "mb-3");

    // Bubble styling with modern light contextual colors
    const messageDiv = document.createElement("div");
    messageDiv.classList.add("p-2", "px-3", "rounded-3", "shadow-sm");
    messageDiv.style.maxWidth = "75%";
    messageDiv.style.wordBreak = "break-word";

    if (sender === "user") {
        wrapper.classList.add("justify-content-end");
        messageDiv.classList.add("bg-primary-subtle", "text-primary-emphasis");
    } else {
        wrapper.classList.add("justify-content-start");
        messageDiv.classList.add("bg-body-secondary", "text-body-emphasis");
    }

    messageDiv.innerText = message;
    wrapper.appendChild(messageDiv);
    chatContainer.appendChild(wrapper);

    // Auto Scroll directly to bottom
    chatContainer.scrollTop = chatContainer.scrollHeight;

    return messageDiv;
}

// Global variable tracking the filename
let currentPdfName = "";

async function uploadPDF(password = "") {
    console.log("Button click");
    try {
        const fileInput = document.getElementById("pdfFile");
        const file = fileInput.files[0];

        if (!file) {
            alert("Please select PDF");
            return;
        }

        const formData = new FormData();
        formData.append("file", file);

         if (password) {
        formData.append( "password", password )
        }

        const response = await fetch("/upload-pdf", {
            method: "POST",
            body: formData
        });

        const data = await response.json();
        console.log("Upload response data:", data);

        if (data.status == "102") {
            const pwd = prompt( "Enter PDF Password" );
            if (pwd) {
                uploadPDF(pwd)
            }
         return
        }

        if (data.status == "103") {
            const pwd = prompt( "Wrong Password. Try Again" )
            if (pwd) {
                uploadPDF(pwd)
            }
            return
        }

        alert(data.message)



        if (data.status == "100" || data.status == 100) {
            currentPdfName = file.name;
            console.log("CURRENT PDF SUCCESSFULLY SET TO:", currentPdfName);
            alert("PDF NAME = " + file.name);

        }
         else {
            alert(data.error || "Upload failed: Invalid status code received.");
        }
    } catch (error) {
        console.error(error);
        alert("Upload failed");
    }
}

async function askQuestion() {
    const fileInput = document.getElementById("pdfFile");

    if (!currentPdfName && fileInput && fileInput.files[0]) {
        currentPdfName = fileInput.files[0].name;
        console.log("Fallback applied. Found selected file:", currentPdfName);
    }

    if (!currentPdfName) {
        alert("Error: No PDF loaded. Please select or upload a PDF file first.");
        return;
    }

    try {
        const questionInput = document.getElementById("question");
        const question = questionInput.value;

        if (!question) {
            alert("Enter question");
            return;
        }

        // Add User Message right-aligned
        addMessage(question, "user");

        // Clear Input box immediately
        questionInput.value = "";

        // Add Thinking Message left-aligned
        const thinkingDiv = addMessage("Thinking...", "ai");

        console.log("Sending payload to /ask:", {
            question: question,
            session_id: "user_1",
            collection_name: currentPdfName
        });

        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question,
                session_id: "user_1",
                collection_name: currentPdfName
            })
        });

        const data = await response.json();
        console.log("ANSWER RESPONSE:", data);

        if (thinkingDiv) {
            if (data.status == "200" || data.status == 200) {
                thinkingDiv.innerText = data.answer;
            } else {
                thinkingDiv.innerText = data.message || (data.detail && data.detail[0] ? data.detail[0].msg : null) || "Error processing your request.";
            }
        }
    } catch (error) {
        console.error(error);
        addMessage("Something went wrong processing request", "ai");
    }
}