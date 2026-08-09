const documentList = document.getElementById("documentList");

async function loadDocuments() {
    try {
        const data = await apiRequest(
            "/api/documents/"
        );

        if (data.count === 0) {
            documentList.innerHTML = `
                <div class="empty-state">
                    <h2>No documents yet.</h2>
                    <p>
                        Upload your first certificate, resume,
                        project report or internship letter.
                    </p>

                    <a href="upload.html" class="primary-button">
                        Upload Document
                    </a>
                </div>
            `;

            return;
        }

        documentList.innerHTML = "";

        data.documents.forEach((doc) => {

            const card = document.createElement("div");

            card.className = "document-card";

            card.innerHTML = `
                <div class="document-icon">
                    ${doc.file_type.replace(".", "").toUpperCase()}
                </div>

                <div class="document-info">
                    <h3>${doc.filename}</h3>
                    <span>${doc.file_type.toUpperCase()}</span>
                </div>
            `;

            documentList.appendChild(card);
        });

    } catch (error) {

        documentList.innerHTML = `
            <div class="empty-state">
                <h2>Unable to load documents.</h2>
                <p>${error.message}</p>
            </div>
        `;
    }
}

loadDocuments();