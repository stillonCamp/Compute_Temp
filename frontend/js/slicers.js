let activeFilters = {
    sectors: [],
    groups: [],
    markets: [],
    environments: []
};

export function renderSlicers(taxonomy, onFilterChangeCallback) {
    const container = document.getElementById("filters-sidebar");
    container.innerHTML = ""; 

    const categoryMap = {
        sectors: "Sectors",
        groups: "Industry Groups",
        markets: "Markets",
        environments: "Environments"
    };

    for (const [backendKey, uiLabel] of Object.entries(categoryMap)) {
        const items = taxonomy[backendKey] || [];
        if (items.length === 0) continue;

        const groupDiv = document.createElement("div");
        groupDiv.className = "filter-group";

        const header = document.createElement("h4");
        header.textContent = uiLabel;
        groupDiv.appendChild(header);

        items.forEach(item => {
            const label = document.createElement("label");
            label.className = "filter-item";

            const checkbox = document.createElement("input");
            checkbox.type = "checkbox";
            checkbox.value = item;
            
            checkbox.addEventListener("change", (e) => {
                handleFilterToggle(backendKey, item, e.target.checked);
                onFilterChangeCallback(activeFilters);
            });

            label.appendChild(checkbox);
            label.appendChild(document.createTextNode(` ${item}`));
            groupDiv.appendChild(label);
        });

        container.appendChild(groupDiv);
    }
}

function handleFilterToggle(backendKey, value, isChecked) {
    if (isChecked) {
        activeFilters[backendKey].push(value);
    } else {
        activeFilters[backendKey] = activeFilters[backendKey].filter(item => item !== value);
    }
}