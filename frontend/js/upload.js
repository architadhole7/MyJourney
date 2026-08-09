const fileInput = document.getElementById("fileInput");
const dropZone = document.getElementById("dropZone");
const selectedFile = document.getElementById("selectedFile");
const fileName = document.getElementById("fileName");
const fileSize = document.getElementById("fileSize");
const uploadButton = document.getElementById("uploadButton");
const uploadStatus = document.getElementById("uploadStatus");


let currentFile = null;


function selectFile(file) {
    if (!file) {
        return;
    }

    const extension = file.name
        .substring(file.name.lastIndexOf("."))
        .toLowerCase();

    if (![".pdf", ".docx"].includes(extension)) {
        uploadStatus.textContent =
            "Please select a PDF or DOCX file.";

        uploadStatus.style.color = "#b42318";

        return;
    }

    currentFile = file;

    fileName.textContent = file.name;

    fileSize.textContent =
        `${(file.size / 1024).toFixed(1)} KB`;

    selectedFile.hidden = false;

    uploadStatus.textContent = "";
}


fileInput.addEventListener("change", (event) => {
    selectFile(event.target.files[0]);
});


dropZone.addEventListener("dragover", (event) => {
    event.preventDefault();

    dropZone.classList.add("dragover");
});


dropZone.addEventListener("dragleave", () => {
    dropZone.classList.remove("dragover");
});


dropZone.addEventListener("drop", (event) => {
    event.preventDefault();

    dropZone.classList.remove("dragover");

    selectFile(event.dataTransfer.files[0]);
});


uploadButton.addEventListener("click", async () => {

    if (!currentFile) {
        return;
    }

    const formData = new FormData();

    formData.append("file", currentFile);

    uploadButton.disabled = true;
    uploadButton.textContent = "Uploading...";

    uploadStatus.textContent = "Uploading document...";
    uploadStatus.style.color = "#555";

    try {

        const result = await apiRequest(
            "/api/upload/",
            {
                method: "POST",
                body: formData
            }
        );

        uploadStatus.textContent =
            `✓ ${result.message}`;

        uploadStatus.style.color = "#157347";

        uploadButton.textContent = "Uploaded";

    } catch (error) {

        uploadStatus.textContent =
            `Upload failed: ${error.message}`;

        uploadStatus.style.color = "#b42318";

        uploadButton.disabled = false;
        uploadButton.textContent = "Upload";
    }
});