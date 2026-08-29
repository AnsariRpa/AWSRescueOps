const API_URL =
    "https://m8bla0c3m3.execute-api.us-east-1.amazonaws.com/Prod";

let currentScenario = null;
let playerId = "player-" + Math.random().toString(36).substring(2, 10);

const loadingScreen = document.getElementById("loadingScreen");
const scenarioScreen = document.getElementById("scenarioScreen");
const resultsScreen = document.getElementById("resultsScreen");
const leaderboardScreen = document.getElementById("leaderboardScreen");

function showScreen(screen) {
    [loadingScreen, scenarioScreen, resultsScreen, leaderboardScreen]
        .forEach(s => s.classList.remove("active"));

    screen.classList.add("active");
}


async function loadScenario() {

    showScreen(loadingScreen);

    try {
        const response = await fetch(`${API_URL}/scenario`);

        if (!response.ok) {
            throw new Error("Failed to load scenario");
        }

        const data = await response.json();

        currentScenario = data.scenario;

        renderScenario();

        showScreen(scenarioScreen);

    } catch (error) {
        console.error(error);

        loadingScreen.innerHTML = `
            <h2>Unable to load scenario</h2>
            <p>Please refresh and try again.</p>
        `;
    }
}


function renderScenario() {

    document.getElementById("scenarioTitle").textContent =
        currentScenario.title;

    document.getElementById("location").textContent =
        currentScenario.location;

    document.getElementById("emergencyType").textContent =
        currentScenario.emergencyType;

    document.getElementById("difficulty").textContent =
        `Difficulty ${currentScenario.difficulty}/10`;

    document.getElementById("briefing").textContent =
        currentScenario.briefing;


    const objectivesContainer =
        document.getElementById("objectives");

    objectivesContainer.innerHTML = "";

    currentScenario.objectives.forEach(objective => {

        const div = document.createElement("div");

        div.className = "objective";
        div.textContent = objective;

        objectivesContainer.appendChild(div);
    });


    const questionsContainer =
        document.getElementById("questions");

    questionsContainer.innerHTML = "";


    currentScenario.questions.forEach((question, index) => {

        const card = document.createElement("div");

        card.className = "question-card";

        let choicesHTML = "";

        question.choices.forEach(choice => {

            choicesHTML += `
                <div class="choice">

                    <input
                        type="radio"
                        id="${question.questionId}-${choice.id}"
                        name="${question.questionId}"
                        value="${choice.id}"
                    >

                    <label for="${question.questionId}-${choice.id}">

                        <span class="choice-letter">
                            ${choice.id}
                        </span>

                        <span>
                            ${escapeHTML(choice.text)}
                        </span>

                    </label>

                </div>
            `;
        });


        card.innerHTML = `
            <div class="question-number">
                DECISION ${index + 1}
            </div>

            <div class="question-text">
                ${escapeHTML(question.question)}
            </div>

            <div class="choices">
                ${choicesHTML}
            </div>
        `;

        questionsContainer.appendChild(card);
    });


    document.getElementById("questionProgress").textContent =
        `${currentScenario.questions.length} decisions`;
}


function escapeHTML(value) {

    const div = document.createElement("div");

    div.textContent = value;

    return div.innerHTML;
}


async function submitResponse() {

    const answers = {};

    for (const question of currentScenario.questions) {

        const selected =
            document.querySelector(
                `input[name="${question.questionId}"]:checked`
            );

        if (!selected) {
            alert(
                `Please answer ${question.questionId} before submitting.`
            );
            return;
        }

        answers[question.questionId] = selected.value;
    }


    const button = document.getElementById("submitButton");

    button.disabled = true;
    button.textContent = "Evaluating Response...";


    try {

        const response = await fetch(`${API_URL}/response`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                playerId: playerId,
                scenarioId: currentScenario.scenarioId,
                answers: answers
            })
        });


        if (!response.ok) {
            throw new Error("Failed to submit response");
        }


        const result = await response.json();

        renderResults(result);

        showScreen(resultsScreen);

    } catch (error) {

        console.error(error);

        alert(
            "Unable to submit your response. Please try again."
        );

        button.disabled = false;
        button.textContent = "Submit Response →";
    }
}


function renderResults(result) {

    document.getElementById("score").textContent =
        result.score;

    document.getElementById("percentage").textContent =
        `${result.percentage}%`;


    const resultsContainer =
        document.getElementById("results");

    resultsContainer.innerHTML = "";


    result.results.forEach(item => {

        const div = document.createElement("div");

        div.className = "result-item";

        div.innerHTML = `
            <div class="result-header">
                <strong>${item.questionId}</strong>
                <span class="result-score">
                    ${item.score} points
                </span>
            </div>

            <div class="result-rationale">
                ${escapeHTML(item.rationale)}
            </div>
        `;

        resultsContainer.appendChild(div);
    });
}


async function loadLeaderboard() {

    showScreen(leaderboardScreen);

    const container =
        document.getElementById("leaderboard");

    container.innerHTML =
        "<p>Loading rankings...</p>";


    try {

        const response =
            await fetch(`${API_URL}/leaderboard`);

        if (!response.ok) {
            throw new Error("Failed to load leaderboard");
        }

        const data = await response.json();

        container.innerHTML = "";


        if (!data.leaderboard.length) {

            container.innerHTML =
                "<p>No scores yet.</p>";

            return;
        }


        data.leaderboard.forEach(player => {

            const row = document.createElement("div");

            row.className = "leaderboard-row";

            row.innerHTML = `
                <div class="rank">
                    #${player.rank}
                </div>

                <div class="player">
                    ${escapeHTML(player.playerId)}
                </div>

                <div class="leader-score">
                    ${player.score}
                </div>

                <div class="leader-percentage">
                    ${player.percentage}%
                </div>
            `;

            container.appendChild(row);
        });

    } catch (error) {

        console.error(error);

        container.innerHTML =
            "<p>Unable to load leaderboard.</p>";
    }
}


document
    .getElementById("submitButton")
    .addEventListener("click", submitResponse);


document
    .getElementById("leaderboardButton")
    .addEventListener("click", loadLeaderboard);


document
    .getElementById("restartButton")
    .addEventListener("click", loadScenario);


loadScenario();