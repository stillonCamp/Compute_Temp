import { fetchPlatformData } from './api.js';
import { renderSlicers } from './slicers.js';
import { renderManuals } from './viewer.js';

let ALL_MANUALS = [];
let ACTIVE_TAXONOMY = {};
let CURRENT_FILTERS = { sectors: [], groups: [], markets: [], environments: [] };
let SEARCH_QUERY = "";

async function initApp() {
    console.log("🚀 Running UI Composition Engine...");
    
    const data = await fetchPlatformData();
    ALL_MANUALS = data.manuals || [];
    ACTIVE_TAXONOMY = data.taxonomy || {};

    const enterBtn = document.getElementById("enter-engine-btn");
    if (enterBtn) {
        enterBtn.addEventListener("click", () => {
            revealDashboard();
        });
    }
}

function revealDashboard() {
    const splash = document.getElementById("splash-gate");
    const appWrapper = document.getElementById("main-application-wrapper");

    if (splash) splash.classList.add("splash-fade-out");
    if (appWrapper) appWrapper.classList.remove("hidden-engine");

    setTimeout(() => {
        if (splash) splash.remove();
    }, 500);

    // Bind real-time search typing listener
    const searchInput = document.getElementById("engine-search");
    if (searchInput) {
        searchInput.addEventListener("input", (e) => {
            SEARCH_QUERY = e.target.value.toLowerCase().trim();
            executeCombinedFilter();
        });
    }

    renderSlicers(ACTIVE_TAXONOMY, applySlicerFilters);
    renderManuals(ALL_MANUALS);
}

function applySlicerFilters(activeFilters) {
    CURRENT_FILTERS = activeFilters;
    executeCombinedFilter();
}

function executeCombinedFilter() {
    const filteredResults = ALL_MANUALS.filter(manual => {
        // 1. Evaluate Slicer Match Assertions
        const matchSector = CURRENT_FILTERS.sectors.length === 0 || CURRENT_FILTERS.sectors.includes(manual.sector);
        const matchGroup = CURRENT_FILTERS.groups.length === 0 || CURRENT_FILTERS.groups.includes(manual.group);
        const matchMarket = CURRENT_FILTERS.markets.length === 0 || CURRENT_FILTERS.markets.includes(manual.market);
        const matchEnv = CURRENT_FILTERS.environments.length === 0 || CURRENT_FILTERS.environments.includes(manual.environment);
        const matchesSlicers = matchSector && matchGroup && matchMarket && matchEnv;

        // 2. Evaluate Global Text Query Search Target Match
        if (!SEARCH_QUERY) return matchesSlicers;

        const titleText = (manual.title || "").toLowerCase();
        const descriptionText = (manual.description || "").toLowerCase();
        const contentText = (manual.content || "").toLowerCase();
        
        const matchesSearch = titleText.includes(SEARCH_QUERY) || 
                              descriptionText.includes(SEARCH_QUERY) || 
                              contentText.includes(SEARCH_QUERY);

        return matchesSlicers && matchesSearch;
    });

    renderManuals(filteredResults);
}

document.addEventListener("DOMContentLoaded", initApp);