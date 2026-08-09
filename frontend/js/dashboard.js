const documentCount = document.getElementById("documentCount");


async function loadDashboard() {

    try {

        const data = await apiRequest(
            "/api/documents/"
        );

        documentCount.textContent = data.count;

    } catch (error) {

        documentCount.textContent = "—";

        console.error(
            "Dashboard error:",
            error
        );
    }
}


loadDashboard();