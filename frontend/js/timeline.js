async function loadTimeline() {

    try {

        const data = await apiRequest(
            "/api/timeline/"
        );

        console.log(
            "Timeline data:",
            data
        );

    } catch (error) {

        console.error(
            "Timeline error:",
            error
        );
    }
}


loadTimeline();