// ============================================================
// Video Creator Studio
// ============================================================

const app = {
    projectId: null,
    audioFiles: [],
    imageFiles: []
};

// ============================================================
// UI Helpers
// ============================================================

function setProjectStatus(status) {
    document.getElementById("project-status").textContent = status;
}

function updateCounts() {

    document.getElementById("audio-count").textContent =
        app.audioFiles.length;

    document.getElementById("image-count").textContent =
        app.imageFiles.length;

    document.getElementById("audio-upload-count").textContent =
        app.audioFiles.length;

    document.getElementById("image-upload-count").textContent =
        app.imageFiles.length;

}

function enableUploads() {

    document.getElementById("audio-input").disabled = false;

    document.getElementById("image-input").disabled = false;

}

function disableUploads() {

    document.getElementById("audio-input").disabled = true;

    document.getElementById("image-input").disabled = true;

}

disableUploads();

document.getElementById("validate-btn").disabled = true;



// ============================================================
// Create Project
// ============================================================

async function createProject() {

    try {

        const response = await fetch("/api/project/new", {

            method: "POST"

        });

        if (!response.ok)
            throw new Error("Unable to create project.");

        const data = await response.json();

        app.projectId = data.project_id;

        setProjectStatus("Ready");

        enableUploads();

        console.log(data);

        alert("Project Created Successfully");

    }

    catch (err) {

        console.error(err);

        alert(err.message);

    }

}

document
    .getElementById("create-project-btn")
    .addEventListener("click", createProject);


// ============================================================
// Upload Audio
// ============================================================

document
    .getElementById("audio-input")
    .addEventListener("change", uploadAudio);

async function uploadAudio(event) {

    if (!app.projectId)
        return;

    const files = event.target.files;

    const formData = new FormData();

    for (const file of files) {

        formData.append("files", file);

    }

    try {

        const response = await fetch(

            `/api/upload/audio/${app.projectId}`,

            {

                method: "POST",

                body: formData

            }

        );

        const result = await response.json();

        app.audioFiles = result.uploaded;

        updateCounts();

	checkValidationReady();

        console.log(result);

    }

    catch (err) {

        console.error(err);

        alert("Audio upload failed.");

    }

}


// ============================================================
// Upload Images
// ============================================================

document
    .getElementById("image-input")
    .addEventListener("change", uploadImages);

async function uploadImages(event) {

    if (!app.projectId)
        return;

    const files = event.target.files;

    const formData = new FormData();

    for (const file of files) {

        formData.append("files", file);

    }

    try {

        const response = await fetch(

            `/api/upload/images/${app.projectId}`,

            {

                method: "POST",

                body: formData

            }

        );

        const result = await response.json();

        app.imageFiles = result.uploaded;

        updateCounts();

	checkValidationReady();

        console.log(result);

    }

    catch (err) {

        console.error(err);

        alert("Image upload failed.");

    }

}


function checkValidationReady() {

    if (
        app.audioFiles.length > 0 &&
        app.imageFiles.length > 0
    ) {

        document
            .getElementById("validate-btn")
            .disabled = false;

    }

}



async function validateProject() {

    try {

        const response = await fetch(

            `/api/project/validate/${app.projectId}`,

            {

                method: "POST"

            }

        );

        const result = await response.json();

        document.getElementById("audio-count").textContent =
            result.audio_files;

        document.getElementById("image-count").textContent =
            result.image_files;

        document.getElementById("matched-count").textContent =
            result.matched;

        document.getElementById("missing-count").textContent =
            result.missing_audio.length +
            result.missing_images.length;

        if (result.success) {

            document
                .getElementById("create-video-btn")
                .disabled = false;

            alert("Validation Successful");

        }

        else {

            document
                .getElementById("create-video-btn")
                .disabled = true;

            alert("Validation Failed");

            console.log(result);

        }

    }

    catch (err) {

        console.error(err);

        alert("Validation Failed");

    }

}
document
    .getElementById("validate-btn")
    .addEventListener("click", validateProject);
