export function renderManuals(manuals) {
    const container = document.getElementById("tutorials-grid");
    container.innerHTML = ""; 

    if (!manuals || manuals.length === 0) {
        container.innerHTML = "<p>No updates match selected criteria.</p>";
        return;
    }

    manuals.forEach(manual => {
        const card = document.createElement("div");
        card.className = "manual-card";

        card.innerHTML = `
            <h3>${manual.title || "Untitled"}</h3>
            <p>${manual.content ? manual.content.substring(0, 120) + "..." : ""}</p>
            <div>
                <span class="tag">${manual.sector || ""}</span>
                <span class="tag">${manual.market || ""}</span>
                <span class="tag">${manual.environment || ""}</span>
            </div>
        `;

        container.appendChild(card);
    });
}