// This file acts as your universal wrapper. If data-stream isn't ready, it fetches.

export async function fetchPlatformData() {
    try {
        // Points directly to the file Python just dropped in the same directory
        const module = await import('./data-stream.js');
        return module.PLATFORM_DATA;
    } catch (e) {
        console.log("Local data-stream file not parsed, falling back to network api call...");
        try {
            const response = await fetch("http://127.0.0.1:8000/api/data");
            return await response.json();
        } catch (err) {
            console.error("Connection Error:", err);
            return { taxonomy: {}, manuals: [] };
        }
    }
}