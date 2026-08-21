// ============================================================
// RecruitIQ - Resume Screener Frontend
// ============================================================

// ---------- Form Elements ----------
const form = document.getElementById("analyzeForm");
const scanBtn = document.getElementById("scanBtn");
const errorMsg = document.getElementById("errorMsg");

// ---------- File Upload ----------
const dropzone = document.getElementById("dropzone");
const resumeFile = document.getElementById("resumeFile");
const dropzoneInner = document.getElementById("dropzoneInner");
const dropzoneText = dropzoneInner
  ? dropzoneInner.querySelector(".dropzone-text")
  : null;

// ---------- Readout ----------
const readoutEmpty = document.getElementById("readoutEmpty");
const readoutLoading = document.getElementById("readoutLoading");
const readoutContent = document.getElementById("readoutContent");
const loadingText = document.getElementById("loadingText");

// ---------- Gauge ----------
const gaugeFill = document.getElementById("gaugeFill");
const gaugeNeedle = document.getElementById("gaugeNeedle");
const gaugeScore = document.getElementById("gaugeScore");

// ---------- Recommendation ----------
const verdictBadge = document.getElementById("verdictBadge");
const verdictReason = document.getElementById("verdictReason");

// ---------- Scores ----------
const skillOverlapVal = document.getElementById("skillOverlapVal");
const textSimVal = document.getElementById("textSimVal");
const expVal = document.getElementById("expVal");

// ---------- Skills ----------
const matchedList = document.getElementById("matchedList");
const missingList = document.getElementById("missingList");
const extraList = document.getElementById("extraList");

const matchedCount = document.getElementById("matchedCount");
const missingCount = document.getElementById("missingCount");
const extraCount = document.getElementById("extraCount");

// ---------- History ----------
const logTableBody = document.getElementById("logTableBody");
const clearLogBtn = document.getElementById("clearLogBtn");


// ============================================================
// FILE DROPZONE
// ============================================================

if (dropzone && resumeFile) {

  // Click dropzone to open file browser
  dropzone.addEventListener("click", () => {
    resumeFile.click();
  });


  // Drag over
  dropzone.addEventListener("dragover", (e) => {
    e.preventDefault();
    dropzone.classList.add("dragover");
  });


  // Drag leave
  dropzone.addEventListener("dragleave", () => {
    dropzone.classList.remove("dragover");
  });


  // Drop file
  dropzone.addEventListener("drop", (e) => {

    e.preventDefault();

    dropzone.classList.remove("dragover");

    if (e.dataTransfer.files.length > 0) {

      try {
        resumeFile.files = e.dataTransfer.files;
      } catch (error) {
        console.error("Unable to assign dropped file:", error);
      }

      updateDropzoneLabel();
    }
  });


  // Normal file selection
  resumeFile.addEventListener("change", updateDropzoneLabel);
}


// ============================================================
// UPDATE FILE NAME
// ============================================================

function updateDropzoneLabel() {

  if (!resumeFile || !dropzoneText) {
    return;
  }

  if (resumeFile.files.length > 0) {

    dropzoneText.textContent = resumeFile.files[0].name;

    dropzoneText.classList.add("has-file");

  } else {

    dropzoneText.textContent =
      "Drop PDF / DOCX / TXT, or click to browse";

    dropzoneText.classList.remove("has-file");
  }
}


// ============================================================
// FORM SUBMISSION
// ============================================================

if (form) {

  form.addEventListener("submit", async (e) => {

    e.preventDefault();

    // Hide previous error
    hideError();


    // Get input values
    const jobTitleElement = document.getElementById("jobTitle");
    const jobDescriptionElement =
      document.getElementById("jobDescription");


    const jobTitle = jobTitleElement
      ? jobTitleElement.value.trim()
      : "";


    const jobDescription = jobDescriptionElement
      ? jobDescriptionElement.value.trim()
      : "";


    const file =
      resumeFile && resumeFile.files.length > 0
        ? resumeFile.files[0]
        : null;


    // --------------------------------------------------------
    // VALIDATION
    // --------------------------------------------------------

    if (!file) {

      showError("Please attach a resume file.");

      return;
    }


    if (!jobDescription) {

      showError("Please enter a job description.");

      return;
    }


    // Check file type
    const allowedExtensions = [
      ".pdf",
      ".docx",
      ".txt"
    ];


    const fileName = file.name.toLowerCase();


    const validFile = allowedExtensions.some(
      (extension) => fileName.endsWith(extension)
    );


    if (!validFile) {

      showError(
        "Unsupported file type. Please upload PDF, DOCX, or TXT."
      );

      return;
    }


    // --------------------------------------------------------
    // CREATE FORM DATA
    // --------------------------------------------------------

    const fd = new FormData();

    fd.append("resume", file);

    fd.append(
      "job_description",
      jobDescription
    );

    fd.append(
      "job_title",
      jobTitle
    );


    // --------------------------------------------------------
    // START ANALYSIS
    // --------------------------------------------------------

    setLoading(true);


    try {

      console.log("Starting resume analysis...");


      const res = await fetch(
        "/api/analyze",
        {
          method: "POST",
          body: fd
        }
      );


      console.log(
        "Server response status:",
        res.status
      );


      // ------------------------------------------------------
      // GET RESPONSE CONTENT TYPE
      // ------------------------------------------------------

      const contentType =
        res.headers.get("content-type") || "";


      // ------------------------------------------------------
      // HANDLE NON-JSON RESPONSE
      // ------------------------------------------------------

      if (!contentType.includes("application/json")) {

        const text = await res.text();

        console.error(
          "Server returned non-JSON response:",
          text
        );


        throw new Error(
          `Server returned an invalid response (${res.status}).`
        );
      }


      // ------------------------------------------------------
      // PARSE JSON
      // ------------------------------------------------------

      const data = await res.json();


      console.log(
        "Analysis result:",
        data
      );


      // ------------------------------------------------------
      // HANDLE BACKEND ERROR
      // ------------------------------------------------------

      if (!res.ok) {

        throw new Error(
          data.detail ||
          data.message ||
          "Analysis failed."
        );
      }


      // ------------------------------------------------------
      // CHECK RESULT
      // ------------------------------------------------------

      if (
        data.match_score === undefined ||
        data.match_score === null
      ) {

        console.error(
          "Invalid analysis response:",
          data
        );


        throw new Error(
          "The server returned an incomplete analysis result."
        );
      }


      // ------------------------------------------------------
      // RENDER RESULT
      // ------------------------------------------------------

      renderResult(data);


      // ------------------------------------------------------
      // REFRESH HISTORY
      // ------------------------------------------------------

      loadHistory();


    } catch (err) {

      console.error(
        "Resume analysis error:",
        err
      );


      showError(
        err.message ||
        "Something went wrong. Please try again."
      );


      // Show empty state after error
      if (readoutEmpty) {
        readoutEmpty.hidden = false;
      }


      if (readoutContent) {
        readoutContent.hidden = true;
      }


    } finally {

      // Re-enable button
      setLoading(false);
    }

  });
}


// ============================================================
// ERROR MESSAGE
// ============================================================

function showError(message) {

  if (!errorMsg) {
    return;
  }

  errorMsg.textContent = message;

  errorMsg.hidden = false;
}


function hideError() {

  if (!errorMsg) {
    return;
  }

  errorMsg.hidden = true;

  errorMsg.textContent = "";
}


// ============================================================
// BUTTON STATE
// ============================================================
// IMPORTANT:
// The old version showed a loading screen.
// This version DOES NOT show the loading screen.
// It only disables the button.
// ============================================================

function setLoading(isLoading) {

  if (!scanBtn) {
    return;
  }


  if (isLoading) {

    // Disable button
    scanBtn.disabled = true;

    // Change button text
    scanBtn.textContent = "Analyzing...";


    // DO NOT SHOW LOADING SCREEN
    if (readoutLoading) {

      readoutLoading.hidden = true;

      readoutLoading.style.display = "none";
    }


  } else {

    // Enable button
    scanBtn.disabled = false;

    // Restore button
    scanBtn.textContent = "Run Analysis →";


    // Keep loading UI hidden
    if (readoutLoading) {

      readoutLoading.hidden = true;

      readoutLoading.style.display = "none";
    }
  }
}


// ============================================================
// RENDER ANALYSIS RESULT
// ============================================================

function renderResult(data) {

  // Hide empty state
  if (readoutEmpty) {
    readoutEmpty.hidden = true;
  }


  // Hide loading state
  if (readoutLoading) {

    readoutLoading.hidden = true;

    readoutLoading.style.display = "none";
  }


  // Show result
  if (readoutContent) {
    readoutContent.hidden = false;
  }


  // ----------------------------------------------------------
  // MATCH SCORE
  // ----------------------------------------------------------

  const rawScore = Number(data.match_score) || 0;

  const score = Math.max(
    0,
    Math.min(100, rawScore)
  );


  // ----------------------------------------------------------
  // GAUGE
  // ----------------------------------------------------------

  if (gaugeFill) {

    const offset = 100 - score;

    gaugeFill.style.strokeDashoffset = offset;


    // Default color
    let gaugeColor =
      "var(--accent-teal)";


    if (
      data.recommendation ===
      "Good Candidate"
    ) {

      gaugeColor =
        "var(--accent-amber)";
    }


    if (
      data.recommendation ===
      "Low Match"
    ) {

      gaugeColor =
        "var(--accent-red)";
    }


    gaugeFill.style.stroke =
      gaugeColor;
  }


  // ----------------------------------------------------------
  // GAUGE NEEDLE
  // ----------------------------------------------------------

  if (gaugeNeedle) {

    const angle =
      (score / 100) * 180 - 90;


    gaugeNeedle.style.transform =
      `rotate(${angle}deg)`;
  }


  // ----------------------------------------------------------
  // SCORE NUMBER
  // ----------------------------------------------------------

  if (gaugeScore) {

    gaugeScore.textContent =
      Math.round(score);
  }


  // ----------------------------------------------------------
  // RECOMMENDATION
  // ----------------------------------------------------------

  const recommendation =
    data.recommendation ||
    "Low Match";


  if (verdictBadge) {

    verdictBadge.textContent =
      recommendation;


    verdictBadge.className =
      "verdict-badge " +
      recClass(recommendation);
  }


  // ----------------------------------------------------------
  // RECOMMENDATION REASON
  // ----------------------------------------------------------

  if (verdictReason) {

    verdictReason.textContent =
      data.recommendation_reason ||
      "No recommendation reason was provided.";
  }


  // ----------------------------------------------------------
  // SKILL OVERLAP
  // ----------------------------------------------------------

  if (skillOverlapVal) {

    const skillScore =
      Number(data.skill_overlap_score) || 0;


    skillOverlapVal.textContent =
      `${Math.round(skillScore)}%`;
  }


  // ----------------------------------------------------------
  // TEXT SIMILARITY
  // ----------------------------------------------------------

  if (textSimVal) {

    const textScore =
      Number(data.text_similarity_score) || 0;


    textSimVal.textContent =
      `${Math.round(textScore)}%`;
  }


  // ----------------------------------------------------------
  // EXPERIENCE
  // ----------------------------------------------------------

  if (expVal) {

    const years =
      Number(data.years_experience) || 0;


    expVal.textContent =
      years > 0
        ? `${years} yrs`
        : "Not stated";
  }


  // ----------------------------------------------------------
  // SKILLS
  // ----------------------------------------------------------

  const matchedSkills =
    Array.isArray(data.matched_skills)
      ? data.matched_skills
      : [];


  const missingSkills =
    Array.isArray(data.missing_skills)
      ? data.missing_skills
      : [];


  const extraSkills =
    Array.isArray(data.extra_skills)
      ? data.extra_skills
      : [];


  // Render skill chips
  renderChips(
    matchedList,
    matchedSkills,
    "matched"
  );


  renderChips(
    missingList,
    missingSkills,
    "missing"
  );


  renderChips(
    extraList,
    extraSkills,
    "extra"
  );


  // ----------------------------------------------------------
  // COUNTS
  // ----------------------------------------------------------

  if (matchedCount) {

    matchedCount.textContent =
      `(${matchedSkills.length})`;
  }


  if (missingCount) {

    missingCount.textContent =
      `(${missingSkills.length})`;
  }


  if (extraCount) {

    extraCount.textContent =
      `(${extraSkills.length})`;
  }
}


// ============================================================
// RENDER SKILL CHIPS
// ============================================================

function renderChips(
  container,
  items,
  kind
) {

  if (!container) {
    return;
  }


  // Clear previous chips
  container.innerHTML = "";


  // No skills
  if (!items || items.length === 0) {

    const span =
      document.createElement("span");


    span.className =
      "chip-empty";


    span.textContent =
      kind === "missing"
        ? "No gaps found."
        : "None detected.";


    container.appendChild(span);

    return;
  }


  // Add skills
  items.forEach((skill) => {

    const span =
      document.createElement("span");


    span.className =
      `chip ${kind}`;


    span.textContent =
      String(skill);


    container.appendChild(span);
  });
}


// ============================================================
// RECOMMENDATION CSS CLASS
// ============================================================

function recClass(recommendation) {

  if (
    recommendation ===
    "Strong Candidate"
  ) {

    return "strong";
  }


  if (
    recommendation ===
    "Good Candidate"
  ) {

    return "good";
  }


  return "low";
}


// ============================================================
// LOAD HISTORY
// ============================================================

async function loadHistory() {

  if (!logTableBody) {
    return;
  }


  try {

    const res =
      await fetch(
        "/api/history?limit=20"
      );


    // Check response
    if (!res.ok) {

      throw new Error(
        `History request failed: ${res.status}`
      );
    }


    const contentType =
      res.headers.get("content-type") || "";


    if (
      !contentType.includes(
        "application/json"
      )
    ) {

      throw new Error(
        "History endpoint returned invalid data."
      );
    }


    const items =
      await res.json();


    renderLog(
      Array.isArray(items)
        ? items
        : []
    );


  } catch (err) {

    console.error(
      "Failed to load history:",
      err
    );
  }
}


// ============================================================
// RENDER HISTORY TABLE
// ============================================================

function renderLog(items) {

  if (!logTableBody) {
    return;
  }


  // No scans
  if (
    !items ||
    items.length === 0
  ) {

    logTableBody.innerHTML = `
      <tr class="log-empty-row">
        <td colspan="5">
          No scans yet.
        </td>
      </tr>
    `;

    return;
  }


  // Clear table
  logTableBody.innerHTML = "";


  // Add rows
  items.forEach((item) => {

    const tr =
      document.createElement("tr");


    // Date
    let formattedDate = "—";


    if (item.created_at) {

      try {

        const date =
          new Date(
            item.created_at + "Z"
          );


        if (!isNaN(date.getTime())) {

          formattedDate =
            date.toLocaleString();
        }

      } catch (error) {

        console.error(
          "Invalid date:",
          error
        );
      }
    }


    // Recommendation
    const recommendation =
      item.recommendation ||
      "Low Match";


    // Resume filename
    const resumeFilename =
      escapeHtml(
        item.resume_filename ||
        "Unknown"
      );


    // Job title
    const jobTitle =
      escapeHtml(
        item.job_title ||
        "—"
      );


    // Score
    const score =
      Number(item.match_score) || 0;


    tr.innerHTML = `
      <td>
        ${resumeFilename}
      </td>

      <td>
        ${jobTitle}
      </td>

      <td class="score-cell">
        ${Math.round(score)}%
      </td>

      <td>
        <span class="rec-pill ${recClass(recommendation)}">
          ${escapeHtml(recommendation)}
        </span>
      </td>

      <td>
        ${escapeHtml(formattedDate)}
      </td>
    `;


    logTableBody.appendChild(tr);
  });
}


// ============================================================
// ESCAPE HTML
// ============================================================

function escapeHtml(value) {

  const div =
    document.createElement("div");


  div.textContent =
    String(value ?? "");


  return div.innerHTML;
}


// ============================================================
// CLEAR HISTORY
// ============================================================

if (clearLogBtn) {

  clearLogBtn.addEventListener(
    "click",
    async () => {

      try {

        clearLogBtn.disabled = true;


        const res =
          await fetch(
            "/api/history",
            {
              method: "DELETE"
            }
          );


        if (!res.ok) {

          throw new Error(
            "Failed to clear history."
          );
        }


        // Reload history
        await loadHistory();


      } catch (err) {

        console.error(
          "Failed to clear history:",
          err
        );


        showError(
          "Unable to clear scan history."
        );


      } finally {

        clearLogBtn.disabled = false;
      }
    }
  );
}


// ============================================================
// INITIAL PAGE LOAD
// ============================================================

document.addEventListener(
  "DOMContentLoaded",
  () => {

    // Make sure old loading UI is hidden
    if (readoutLoading) {

      readoutLoading.hidden = true;

      readoutLoading.style.display = "none";
    }


    // Load previous scans
    loadHistory();
  }
);