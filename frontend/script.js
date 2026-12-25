
const inputText = document.getElementById("inputText");

const extractBtn = document.getElementById("extractBtn");

const loading = document.getElementById("loading");

const errorMessage = document.getElementById("errorMessage");

const results = document.getElementById("results");

const emptyState = document.getElementById("emptyState");

const charCount = document.getElementById("charCount");

const copyBtn = document.getElementById("copyBtn");

const jsonOutput = document.getElementById("jsonOutput");

let latestResult = null;


// Character counter
inputText.addEventListener("input", () => {
    charCount.textContent =
        `${inputText.value.length} characters`;
});


// Extract information
extractBtn.addEventListener("click", async () => {

    const text = inputText.value.trim();

    // Check empty input
    if (!text) {
        errorMessage.textContent =
            "Please enter some text first.";

        return;
    }

    // Reset previous output
    errorMessage.textContent = "";

    results.classList.add("hidden");
    emptyState.classList.add("hidden");

    loading.classList.remove("hidden");

    extractBtn.disabled = true;

    try {

        // Send request to FastAPI
        const response = await fetch("/extract", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                text: text
            })

        });

        const data = await response.json();

        // Check API errors
        if (!response.ok) {
            throw new Error(
                typeof data.detail === "string"
                    ? data.detail
                    : JSON.stringify(data.detail || data)
            );
        }

        if (!data.success || !data.data) {
            throw new Error("Invalid response from server.");
        }

        // Get extracted information
        const employee = data.data;

        latestResult = employee;

        // Display employee information
        document.getElementById("name").textContent =
            employee.name ?? "Not available";

        document.getElementById("company").textContent =
            employee.company ?? "Not available";

        document.getElementById("role").textContent =
            employee.role ?? "Not available";

        document.getElementById("year").textContent =
            employee.joining_year ?? "Not available";


        // Display skills
        const skillsContainer =
            document.getElementById("skills");

        skillsContainer.replaceChildren();

        employee.skills.forEach(skill => {

            const tag = document.createElement("span");

            tag.className = "skill-tag";

            tag.textContent = skill;

            skillsContainer.appendChild(tag);

        });


        // Display JSON
        jsonOutput.textContent =
            JSON.stringify(employee, null, 4);

        results.classList.remove("hidden");

    }

    catch (error) {

        errorMessage.textContent =
            error.message || "Something went wrong.";

        emptyState.classList.remove("hidden");

    }

    finally {

        loading.classList.add("hidden");

        extractBtn.disabled = false;

    }

});


// Copy JSON
copyBtn.addEventListener("click", async () => {

    if (!latestResult) {
        return;
    }

    try {
        await navigator.clipboard.writeText(
            JSON.stringify(latestResult, null, 4)
        );

        copyBtn.textContent = "Copied!";

        setTimeout(() => {
            copyBtn.textContent = "Copy JSON";
        }, 2000);

    } catch (error) {
        errorMessage.textContent =
            "Unable to copy. Please select and copy the JSON manually.";
    }

});
