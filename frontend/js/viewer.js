export function renderManuals(manuals) {
    const container = document.getElementById("tutorials-grid");
    if (!container) return;
    
    container.innerHTML = ""; 

    if (!manuals || manuals.length === 0) {
        container.innerHTML = "<p>No updates match selected criteria.</p>";
        return;
    }

    manuals.forEach(manual => {
        const card = document.createElement("div");
        card.className = "manual-card";

        // Build tags cleanly if they exist
        const sectorTag = manual.sector ? `<span class="tag">${manual.sector}</span>` : "";
        const marketTag = manual.market ? `<span class="tag">${manual.market}</span>` : "";
        const envTag = manual.environment ? `<span class="tag">${manual.environment}</span>` : "";

        card.innerHTML = `
            <h3>${manual.title || "Untitled"}</h3>
            <p>${manual.description || (manual.content ? manual.content.substring(0, 120) + "..." : "")}</p>
            <div>
                ${sectorTag}
                ${marketTag}
                ${envTag}
            </div>
            <div style="margin-top: 15px;">
                <button class="engage-view-btn" style="cursor:pointer;">Open Manual</button>
            </div>
        `;

        // Bind the reader view directly to the button click
        card.querySelector(".engage-view-btn").addEventListener("click", () => {
            openDocumentReader(manual);
        });

        container.appendChild(card);
    });
}

function openDocumentReader(manual) {
    const container = document.getElementById("tutorials-grid");
    if (!container) return;

    let compiledHtml = manual.content || "";
    
    // Convert basic markdown tags to standard structural elements natively
    compiledHtml = compiledHtml
        .replace(/^# (.*$)/gim, '<h1>$1</h1>')
        .replace(/^## (.*$)/gim, '<h2>$1</h2>')
        .replace(/^### (.*$)/gim, '<h3>$1</h3>')
        .replace(/^\* (.*$)/gim, '<li>$1</li>')
        .replace(/^- (.*$)/gim, '<li>$1</li>')
        .replace(/\*\*(.*)\*\*/gim, '<strong>$1</strong>')
        .replace(/`(.*)`/gim, '<code>$1</code>')
        .replace(/\n/gim, '<br>');

    container.innerHTML = `
        <div class="document-reader-wrapper" style="width: 100%; padding: 20px;">
            <div class="reader-control-panel" style="margin-bottom: 20px;">
                <button id="reader-close-btn" class="terminal-back-btn" style="cursor:pointer;">← Back to Grid</button>
            </div>
            
            <div class="reader-metadata-strip" style="opacity: 0.7; margin-bottom: 15px;">
                <span><strong>Sector:</strong> ${manual.sector || "Unassigned"}</span> | 
                <span><strong>Group:</strong> ${manual.group || "Unassigned"}</span> | 
                <span><strong>Market:</strong> ${manual.market || "General"}</span> | 
                <span><strong>Environment:</strong> ${manual.environment || "General"}</span>
            </div>
            
            <hr class="reader-divider" style="border: 0; border-top: 1px solid #444; margin-bottom: 20px;">
            
            <div class="reader-body-content">
                ${compiledHtml}
            </div>
        </div>
    `;

    // Re-trigger filtering loop to instantly step back and show the original grid list
    document.getElementById("reader-close-btn").addEventListener("click", () => {
        const searchInput = document.getElementById("engine-search");
        if (searchInput) {
            searchInput.dispatchEvent(new Event('input'));
        } else {
            window.location.reload();
        }
    });
}