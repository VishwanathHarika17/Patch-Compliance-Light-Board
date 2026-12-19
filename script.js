
const servers = [
    { id: 1, status: "compliant" },
    { id: 2, status: "pending" },
    { id: 3, status: "noncompliant" }
];

function updateDashboard() {
    let compliant = 0;
    let pending = 0;
    let noncompliant = 0;

    servers.forEach(server => {
        const led = document.getElementById("led" + server.id);
        const status = document.getElementById("status" + server.id);

        led.className = "led";
        led.classList.add(
            server.status === "compliant" ? "green" :
            server.status === "pending" ? "yellow" : "red"
        );

        status.textContent = server.status.toUpperCase();

        if (server.status === "compliant") compliant++;
        else if (server.status === "pending") pending++;
        else noncompliant++;
    });

    document.getElementById("total").textContent = servers.length;
    document.getElementById("compliant").textContent = compliant;
    document.getElementById("pending").textContent = pending;
    document.getElementById("noncompliant").textContent = noncompliant;

    document.getElementById("updated").textContent =
        "Demo data — not connected to AWS yet.";
}

document.getElementById("refreshBtn").addEventListener("click", () => {
    updateDashboard();
});

updateDashboard();
